"""Generate the read-only probe files of the next ebusd test session.

Register reads (50 22), memory reads of the boiler automats (50 00) and telegrams the devices send by themselves; nothing
here can write. Every identifier is computed and compared with the one of the definitions or of an earlier read.
Run: python3 mkprobe.py <output folder>
"""
import sys

H = "# type,circuit,name,comment,QQ,ZZ,PBSB,ID,field,part,type,divider,values,unit,comment\n"


def crc(data):
    """The service's check byte (evidence/register-crc.md): polynomial 0x5C, init = first byte."""
    c = data[0]
    for b in data[1:]:
        for _ in range(8):
            c = ((c << 1) ^ 0x5C) & 0xFF if c & 0x80 else c << 1
        c ^= b
    return c


def ident(body):
    body = bytes.fromhex(body)
    return bytes([crc(body), *body]).hex()


def register(zz, number, name):
    return f"r1,probe{zz},{name},raw,,{zz},5022,{ident(number.to_bytes(2, 'little').hex())},value,s,HEX:2,,,,"


def memory(zz, body, name, n):
    return f"r1,probe{zz},{name},raw,,{zz},5000,{ident(body)},value,s,HEX:{n},,,,"


def heard(circuit, name, qq, zz, pbsb, n):
    return f"u,probe{circuit},{name},raw,{qq},{zz},{pbsb},,value,m,HEX:{n},,,,"


STATES = [register("15", 2702, "OutputMFA2"), register("15", 2600, "InputH1"), register("15", 2574, "Reg2574")]
STATES += [register(zz, 65019, "Voltage") for zz in ("51", "52")]
STATES += [register(zz, 315, "StartOptimisation") for zz in ("35", "75", "f5")]
STATES += [register("35", 109, "Presence")]
# the hot-water push of the session of 2026-12-26, so that one file serves both
STATES += [register(zz, number, name) for number, name in ((3, "Reg0003"), (2575, "Reg2575")) for zz in ("15", "35")]
for zz in ("08", "18"):
    STATES += [memory(zz, "01210125", "DemandRelease", 3), memory(zz, "0165", "FaultCode", 2),
               memory(zz, "016f", "DHWSetpoint", 2)]
for zz, master in (("08", "03"), ("18", "13")):
    STATES += [heard(zz, "Demand", "10", master, "0507", 9), heard(zz, "Status", master, "10", "500a", 13)]

# the entry the selector (2970) points at; the selector is read, never written; 2974 is no field of an entry
LOG = {2970: "Selector", 2971: "Code", 2972: "Type", 2973: "Device", 2975: "Minute", 2976: "Hour", 2977: "Day",
       2978: "Month", 2979: "Year"}
FAULTS = [register(zz, number, "Error" + name) for zz in ("35", "50") for number, name in LOG.items()]
FAULTS += [memory(zz, "06013292", "ErrorEvents", 5) for zz in ("08", "18")]

if __name__ == "__main__":
    for body, want in (("8e0a", "368e0a"), ("280a", "6e280a"), ("fbfd", "45fbfd"), ("3b01", "313b01"), ("6d00", "6c6d00"),
                       ("01210125", "3501210125"), ("0165", "390165"), ("016f", "33016f"), ("06013292", "2a06013292"),
                       ("9c0b", "3f9c0b"), ("9d0b", "639d0b"), ("9f0b", "db9f0b"), ("a30b", "23a30b"), ("0300", "e40300"),
                       ("0f0a", "9a0f0a")):
        assert ident(body) == want, want
    for name, lines in (("l-states", STATES), ("m-fault-log", FAULTS)):
        with open(f"{sys.argv[1]}/{name}.csv", "w") as f:
            f.write(H + "\n".join(lines) + "\n")
        print(name, sum(x.startswith("r1") for x in lines), "reads,", sum(x.startswith("u") for x in lines), "heard")
