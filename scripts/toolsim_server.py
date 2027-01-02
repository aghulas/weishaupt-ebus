"""TCP/step server, profile builder, and interactive console for toolsim."""
import json
import os
import socket
import sys
import threading
import time

from meta.shared import load_toml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TOOL_READINGS = os.path.join(ROOT, "bench", "toolsim-readings.toml")


def _ts():
    mod = sys.modules.get("toolsim")
    if mod is not None and hasattr(mod, "ToolBus"):
        return mod
    return sys.modules["__main__"]


def sum16(data):
    """The 16-bit sum the tool appends to its adapter frames, high byte first."""
    t = sum(data)
    return [(t >> 8) & 0xFF, t & 0xFF]


class ActiveLink:
    """Connection type "Mobile": the tool talks to an active adapter.

    Before transparent mode it sends ten-byte requests `0d 00 00 <command> ...` with a 16-bit sum
    or a CRC-32 appended; the simulator stays silent until the switch (command 20), answers it
    with the frame the tool waits for, and starts the bus. In transparent mode the tool sends
    each telegram as a frame too, read from its code: `0d 00 00 40 00 00`, the telegram without
    escaping and without CRC, the 16-bit sum. The simulator plays the adapter: it puts the
    telegram on the simulated bus (its wire form comes back to the tool), lets the slave answer,
    and acknowledges the answer and sends the SYN itself. Bytes outside a frame are taken as raw
    bus symbols. Every answer here is the simulator's own, not a real adapter's."""

    SWITCH, SEND = 0x20, 0x40
    REPLY = bytes.fromhex("55000d0300fa00000000")
    HEAD = b"\x0d\x00\x00"

    def __init__(self, bus):
        self.bus = bus
        self.buf = b""
        bus.adapter_acks = True
        bus.running.clear()
        bus.link_busy = lambda: bool(self.buf)

    def received(self, data):
        self.bus.rx_at = time.monotonic()
        if self.bus.trace:
            self.bus.note(f"rx {_ts().hx(data)}")
        self.buf += data
        while self.buf:
            if not self.buf.startswith(self.HEAD[:len(self.buf)]):
                i = self.buf.find(self.HEAD)
                raw, self.buf = (self.buf, b"") if i < 0 else (self.buf[:i], self.buf[i:])
                if self.bus.running.is_set():
                    self.bus.received(raw)
                else:
                    self.bus.note(f"before transparent mode, ignored: {_ts().hx(raw)}")
                continue
            if len(self.buf) < 10:
                return
            cmd = self.buf[3]
            if cmd == self.SEND and self.bus.running.is_set():
                used = self._send()
                if used is None:
                    return
                self.buf = self.buf[used:]
                continue
            self.bus.note(f"adapter request {_ts().hx(self.buf[:16])}")
            if cmd == self.SWITCH:
                self.bus.write(self.REPLY)
                if not self.bus.running.is_set():
                    self.bus.note("transparent mode: the bus starts")
                    self.bus.running.set()
                self.buf = b""
                return
            nxt = self.buf.find(self.HEAD, 10)
            self.buf = b"" if nxt < 0 else self.buf[nxt:]

    def _send(self):
        """Bytes used by a send frame at the start of the buffer; None to wait for more."""
        b = self.buf
        for with_qq in (True, False):
            body = 6 + (5 if with_qq else 4)
            if len(b) < body:
                return None
            total = body + b[body - 1] + 2
            if len(b) < total:
                if with_qq:
                    continue
                return None if len(b) < 64 else self._drop()
            frame = list(b[:total])
            if sum16(frame[:-2]) == frame[-2:]:
                tel = frame[6:-2] if with_qq else [0xFF] + frame[6:-2]
                if not with_qq:
                    self.bus.note("send frame without a source address: ff assumed")
                self.bus.adapter_send(tel)
                return total
        return self._drop() if len(b) >= 64 else None

    def _drop(self):
        self.bus.note(f"send frame not understood: {_ts().hx(self.buf[:32])}")
        nxt = self.buf.find(self.HEAD, 1)
        return len(self.buf) if nxt < 0 else nxt


WILDCARDS = {"", "0.0.0.0", "::", "*"}


def serve_tcp(bus, host, port, allow):
    """Accepts the tool from the addresses in `allow` only; one connection at a time."""
    if host in WILDCARDS:
        raise SystemExit("--bind: one address of this machine, never all interfaces")
    if not allow:
        raise SystemExit("--allow: the address of the tool's PC is required")
    with socket.create_server((host, port)) as server:
        server.settimeout(0.2)
        bus.note(f"listening on {host}:{port}, accepting {', '.join(sorted(allow))} only")
        while not bus.stopped.is_set():
            try:
                conn, peer = server.accept()
            except socket.timeout:
                continue
            if peer[0] not in allow:
                bus.note(f"REFUSED a connection from {peer[0]} (not in --allow)")
                conn.close()
                continue
            try:
                conn.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
            except OSError:  # closed by the tool before it was accepted (EINVAL on macOS)
                bus.note("tool connection closed at once")
                conn.close()
                continue
            bus.note(f"tool connected from {peer[0]}")
            bus.write = conn.sendall
            bus._release()
            link = ActiveLink(bus)
            try:
                while True:
                    data = conn.recv(256)
                    if not data:
                        break
                    link.received(data)
            except OSError:
                pass
            bus.running.clear()
            bus.write = None
            bus.note("tool disconnected")
            conn.close()


STEP_LINE = 200  # the longest marker line taken


def parse_step(line):
    """`step <n> start [<text>]` / `step <n> end [<text>]` -> (n, kind, text); anything else None."""
    if len(line) > STEP_LINE or any(ord(c) < 0x20 or c in "[]" for c in line):
        return None
    words = line.split(None, 3)
    if len(words) < 3 or words[0].lower() != "step" or not words[1].isdigit():
        return None
    kind = words[2].lower()
    text = words[3].strip() if len(words) > 3 else ""
    if kind not in ("start", "end"):
        return None
    if kind == "start" and not text:
        text = f"step {words[1]}"  # a start without a name keeps its number as its name
    return int(words[1]), kind, text


def serve_steps(bus, host, port, allow):
    """Step markers: same address and peers as the tool; marker lines only, never a state change."""
    if host in WILDCARDS:
        raise SystemExit("--bind: one address of this machine, never all interfaces")
    with socket.create_server((host, port)) as server:
        server.settimeout(0.2)
        bus.note(f"step markers on {host}:{port}, accepting {', '.join(sorted(allow))} only")
        while not bus.stopped.is_set():
            try:
                conn, peer = server.accept()
            except socket.timeout:
                continue
            if peer[0] not in allow:
                bus.note(f"REFUSED a step-marker connection from {peer[0]} (not in --allow)")
                conn.close()
                continue
            threading.Thread(target=_steps_from, args=(bus, conn), daemon=True).start()


def _steps_from(bus, conn):
    buf = b""
    with conn:
        conn.settimeout(600)
        try:
            while True:
                data = conn.recv(512)
                if not data:
                    break
                buf += data
                while b"\n" in buf:
                    raw, buf = buf.split(b"\n", 1)
                    line = raw.decode("utf-8", "replace").strip()
                    if not line:
                        continue
                    m = parse_step(line)
                    if m:
                        bus.step(*m)
                        conn.sendall(b"ok\n")
                    else:
                        bus.note(f"step marker ignored: {line[:60]!r}")
                        conn.sendall(b"?\n")
                if len(buf) > STEP_LINE:
                    buf = b""
        except OSError:
            pass


# ---------------------------------------------------------------------------------------------


def tool_readings(path=TOOL_READINGS):
    """The readings of bench/toolsim-readings.toml: what the tool asks for that no message
    defines, as recorded (that file says how)."""
    if not path or not os.path.exists(path):
        return []
    return load_toml(path).get("reading", [])


def build(profile_path, fixtures_path, extra_path=TOOL_READINGS):
    profile = _ts().busim.Profile(profile_path)
    readings = _ts().busim.fixture_readings(fixtures_path)
    extra = tool_readings(extra_path)
    devices = {}
    for d in profile.devices.values():
        sd = _ts().SimDevice(d)
        sd.seed(readings)
        sd.seed_extra(r for r in extra if int(r["device"], 16) == d.slave
                      and _ts().busim.hexbytes(r["ident"])[1:] == list(d.ident or []))
        devices[d.slave] = sd
    return profile, devices


def cyclic_traffic(profile_path, tree, fixtures_path):
    """The cyclic telegrams of CYCLIC whose circuits the profile has, with the bytes of the
    fixtures and the IDs of the release in `tree`. A separate busim profile builds them, so that
    the devices' state stays the only source of the answers to the tool."""
    p = _ts().busim.Profile(profile_path)
    have = {src for d in p.devices.values() for _, src in d.circuits}
    spec = [{"fixture": f, "every": every, "first": first} for f, need, every, first in _ts().CYCLIC if need in have]
    # the profile's own passive telegrams, recorded on its installation (a status broadcast,
    # a room unit's demand, another master's scan), unless CYCLIC already sends the same message;
    # its scan cycles are ebusd's, not the installation's, and stay out
    known = {t["fixture"] for t in spec}
    spec += [t for t in p.traffic_spec if "telegram" in t or t.get("fixture") not in known | {None}]
    p.traffic_spec = spec
    p.bind(tree, fixtures_path)
    return p.traffic


CONSOLE_HELP = ("mark <screen> | set <slave> reg <n> <value> | set <slave> mem <area> <addr> <hex> | "
                "unset <slave> reg <n> | unset <slave> mem <area> <addr> | show <slave> reg <n> | "
                "profile <file> [<state file>] | save [<state file>] | quit")


def switch_profile(bus, devices, path, state=None, fixtures=None):
    """Another installation on the running bus, in its recorded state (then a saved state on top).
    The tool keeps its connection: a restart leaves it on a dead one, which only its own restart ends.
    Nothing is replaced unless the profile and the state both load."""
    if bus.cyclic:
        raise ValueError("cyclic telegrams of the first profile are running: restart to change it")
    if fixtures is None:
        fixtures = _ts().FIXTURES
    profile, new = build(path, fixtures)
    if state:
        load_state_file(new, state)
    devices.update(new)
    for slave in [s for s in devices if s not in new]:
        del devices[slave]
    bus.note(f"console: profile {profile.name}: " + seeded_text(devices))


def load_state_file(devices, path):
    with open(path) as f:
        for k, d in json.load(f).items():
            if int(k, 16) in devices:
                devices[int(k, 16)].load_state(d)


def seeded_text(devices):
    return ", ".join(f"{s:02x} ({d.seeded['reg']} reg, {d.seeded['mem']} mem)" for s, d in sorted(devices.items()))


def console_command(bus, devices, words):
    """Run one console command (not save or quit); return the text to print, or None."""
    cmd = words[0].lower()
    if cmd == "mark":
        bus.mark(" ".join(words[1:]))
    elif cmd in ("set", "unset") and words[2] == "reg":
        dev = devices[int(words[1], 16)]
        reg = _ts().num(words[3])
        if cmd == "set":
            val = _ts().num(words[4]) & 0xFFFF
            dev.regs[reg] = val
            bus.note(f"console: {dev.slave:02x} register {reg} = {val:04x}")
        else:
            old = dev.regs.pop(reg, None)
            bus.note(f"console: {dev.slave:02x} register {reg} removed, was {'-' if old is None else f'{old:04x}'}")
    elif cmd == "set" and words[2] == "mem":
        dev = devices[int(words[1], 16)]
        area, addr = _ts().num(words[3]), _ts().num(words[4])
        data = bytes.fromhex("".join(words[5:]))
        for k, b in enumerate(data):
            dev.mem[(area, (addr + k) & 0xFFFF)] = b
        bus.note(f"console: {dev.slave:02x} {_ts().AREAS.get(area, area)} 0x{addr:04x} = {data.hex(' ')}")
    elif cmd == "unset" and words[2] == "mem":
        dev = devices[int(words[1], 16)]
        area, addr = _ts().num(words[3]), _ts().num(words[4])
        old = dev.mem.pop((area, addr & 0xFFFF), None)
        bus.note(f"console: {dev.slave:02x} {_ts().AREAS.get(area, area)} 0x{addr:04x} removed, "
                 f"was {'-' if old is None else f'{old:02x}'}")
    elif cmd == "profile":
        switch_profile(bus, devices, words[1], words[2] if len(words) > 2 else None)
    elif cmd == "show":
        dev = devices[int(words[1], 16)]
        reg = _ts().num(words[3])
        v = dev.regs.get(reg)
        return f"{dev.slave:02x} register {reg}: {'-' if v is None else f'{v} (0x{v:04x})'}"
    else:
        return CONSOLE_HELP
    return None


def console(bus, devices, state_path):
    for line in sys.stdin:
        words = line.split()
        if not words:
            continue
        cmd = words[0].lower()
        if cmd in ("quit", "exit"):
            break
        try:
            if cmd == "save":
                save(devices, words[1] if len(words) > 1 else state_path, bus)
                continue
            text = console_command(bus, devices, words)
            if text:
                print(text, flush=True)
        except (IndexError, KeyError, ValueError, OSError) as e:
            print(f"? {e}", flush=True)
    save(devices, state_path, bus)
    bus.stopped.set()
    os._exit(0)


def save(devices, path, bus):
    if not path:
        return
    with open(path, "w") as f:
        json.dump({f"{a:02x}": d.state() for a, d in sorted(devices.items())}, f, indent=1)
    bus.note(f"state saved to {path}")


