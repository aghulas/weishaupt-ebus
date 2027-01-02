"""Release metadata JSON assembly and summary counts."""
import re
import sys

import hypotheses as hy
from meta.csv_tree import subset_files


def _metadata_mod():
    mod = sys.modules.get("metadata")
    if mod is not None and hasattr(mod, "value_labels"):
        return mod
    return sys.modules["__main__"]


def _assemble_fields(key, m, e, langs, fieldsets, days, vlabels, vfield, clfield, clboiler, target_langs):
    """Build the published field list for one message."""
    _md = _metadata_mod()
    fields = []
    real = [f for f in m["fields"] if not f["type"].startswith("IGN")]
    for i, f in enumerate(m["fields"]):
        if f["type"].startswith("IGN"):
            continue
        o = {k: f[k] for k in ("name", "type", "divisor", "unit", "values", "min", "max", "step") if k in f}
        if "values" in f:
            o["value_labels"] = {raw: vlabels[name] for raw, name in f["values"].items()}
        fdesc = {lang: tree[key]["fields"][i]["comment"] for lang, tree in langs.items()}
        if any(fdesc.values()):
            o["description"] = fdesc
        if e.get("fields"):
            table = fieldsets[e["fields"]]
            k = next(k for k in table if re.fullmatch(k, f["name"]))
            meta = table[k]
            mm = re.fullmatch(k, f["name"])
            if meta.get("skip"):
                o["skip"] = True
            else:
                o["label"] = _md.fmt(meta["label"], mm.groupdict(), days, target_langs)
                o["kind"] = meta.get("kind", e["kind"])
            if meta.get("renamed_from"):
                o["renamed_from"] = mm.expand(meta["renamed_from"])
            if meta.get("guard"):
                o["guard"] = True
            if meta.get("absent") is not None:
                o["absent"] = float(meta["absent"])
            if meta.get("absent_below") is not None:
                o["absent_below"] = float(meta["absent_below"])
            if mm.groupdict():
                o["group"] = _md.group_values(mm.groupdict(), days)
        if len(real) == 1 and "min" not in f and e.get("range"):
            o["min"], o["max"] = e["range"]
        if len(real) == 1 and e.get("absent") is not None:
            o["absent"] = float(e["absent"])
        if len(real) == 1 and e.get("absent_below") is not None:
            o["absent_below"] = float(e["absent_below"])
        if len(real) == 1 and e.get("off") is not None:
            o["off"] = float(e["off"])
        if len(real) == 1 and "step" not in f and e.get("step") is not None:
            o["step"] = e["step"]
        if f["name"] in vfield.get(key, {}):
            o["vendor_codes"] = vfield[key][f["name"]]
        if f["name"] in clfield.get(key, {}):
            o["code_lists"] = clfield[key][f["name"]]
        if f["name"] in clboiler.get(key, {}):
            o["boiler_code_lists"] = clboiler[key][f["name"]]
        fields.append(o)
    return fields


def assemble(side, msgs, resolved, langs):
    """The metadata of a release, as a plain structure. langs: {lang: messages of that tree}."""
    _md = _metadata_mod()
    target_langs = _md._langs_of(side)
    days = side.get("days", {})
    fieldsets = side.get("fields", {})
    vlabels, vprovisional, _ = _md.value_labels(side, msgs)
    vmsg, vfield, vopen, vrecords, _ = _md.vendor_codes(side, msgs)
    clists, clfield, clrecords, _, clboiler = _md.code_lists(side, msgs)
    out_msgs, groups, open_poll, open_range, open_step, open_hyp = {}, {}, [], [], [], []
    alternates = {}
    for key, m in msgs.items():
        r = resolved[key]
        e = r["e"]
        # a record first, then the default the owner decided for the kind, then nothing
        if m["passive"]:
            poll, basis = "passive", "passive"
        elif "poll" in e:
            poll, basis = e["poll"], "record"
        elif e["kind"] in side.get("poll_default", {}):
            poll, basis = side["poll_default"][e["kind"]], "default"
        else:
            poll, basis = None, None
        description = {lang: tree[key]["comment"] for lang, tree in langs.items()}
        fields = _assemble_fields(key, m, e, langs, fieldsets, days, vlabels, vfield, clfield, clboiler, target_langs)
        o = {
            "circuit": m["circuit"], "name": m["name"], "address": m["address"], "device": r["device"],
            "menu": e["menu"], "kind": e["kind"], "label": r["label"], "description": description,
            "read": m["read"], "passive": m["passive"], "poll": poll, "poll_basis": basis,
            "evidence": e["evidence"] + [x for x in dict.fromkeys(vrecords.get(key, []) + clrecords.get(key, []))
                                         if x not in e["evidence"]],
        }
        if e.get("fields"):
            o["compose"] = bool(e.get("compose", False))
        if e.get("status") == "hypothesis":
            o["status"] = "hypothesis"
            if m.get("levels") and set(m["levels"].values()) == {hy.UNCONFIRMED}:
                o["level"] = hy.UNCONFIRMED
            o["hypothesis"] = hy.published(_md.hypothesis_records()[e["hypothesis"]])
            open_hyp.append(key)
        if "same_as" in e:
            o["same_as"] = e["same_as"].format(circuit=m["circuit"], name=m["name"])
        if "shared_with" in e:
            o["shared_with"] = e["shared_with"].format(circuit=m["circuit"], name=m["name"])
        if "renamed_from" in e:
            o["renamed_from"] = e["renamed_from"].format(circuit=m["circuit"], name=m["name"])
        if e.get("family"):
            o["family"] = e["family"]
            o["group"] = r["group_id"]
            if r["groups"]:
                o["position"] = _md.group_values(r["groups"], days)
        if "part_of" in r:  # continues a member: not a member itself
            o["part_of"] = r["part_of"]
        elif e.get("family"):
            g = groups.setdefault((e["family"], m["circuit"], r["group_id"]), {
                "family": e["family"], "circuit": m["circuit"], "device": r["device"],
                "id": r["group_id"], "label": r.get("group_label", r["label"]), "members": []})
            if e.get("stored_only"):
                g["stored_only"] = True
            if "pointer" in e:
                g["pointer"] = dict(e["pointer"])
            g["members"].append(key)
        if m["write"] and "write" in e:  # shared_with: written on the message it names
            w = e["write"]
            o["write"] = {"source": w["source"], "runtime_checksum": m["wcrc"], "risk": w["risk"],
                          "proof": w["proof"], "open": w.get("open", [])}
            if m.get("levels", {}).get("w"):  # the ebusd level of the write line (install)
                o["write"]["level"] = m["levels"]["w"]
            for k in _md.WRITE_RANGE:
                if k in w:
                    o["write"][k] = w[k]
            if "range_source" in w:
                o["write"]["range_source"] = w["range_source"]
            if "write_values" in m:  # fewer entries than the read line's list
                o["write"]["values"] = m["write_values"]
            for bk in ("below", "above"):
                if bk in w:
                    o["write"][bk] = w[bk]
            if "trial" in w:
                o["write"]["trial"] = dict(w["trial"])
            if "stored" in w:
                o["write"]["stored"] = dict(w["stored"])
            if w["proof"] == "family" and key.split("/")[1] == w.get("proof_slot"):
                o["write"]["proof"] = "change-observed"  # the captured slot itself
            elif w["proof"] == "family":
                o["write"]["proof_slot"] = w["proof_slot"]
            f0 = fields[0]
            # a program slot is bounded by its type (quarter hours of a day, enable flags)
            if e.get("kind") == "setting" and "min" not in f0 and "min" not in w:
                open_range.append(key)
            if e.get("kind") == "setting" and "step" not in f0 and "step" not in w:
                open_step.append(key)
        if key in vmsg:
            o["vendor_codes"] = vmsg[key]
        o["fields"] = fields
        if "alternate" in e:  # level service: kept out of `messages` (docs/reference/companion-contract.md)
            a = e["alternate"]
            o["level"] = hy.SERVICE
            o["alternate"] = {"message": hy.twin_of(m, r), "part": a["part"]}
            if "field" in a:
                o["alternate"]["field"] = a["field"]
            if "also" in a:
                o["alternate"]["also"] = [{"message": hy.twin_of(m, r, b), "field": b["field"]} for b in a["also"]]
            alternates[key] = o
            continue
        out_msgs[key] = o
        if poll is None:
            open_poll.append(key)
    devices = {}
    for dev, d in side["devices"].items():
        cs = []
        for c in d["circuits"]:
            a = next(m for m in msgs.values() if m["circuit"] == c)
            cs.append({"circuit": c, "address": a["address"], "file": a["file"]})
            cs += [{"circuit": c, "address": x["address"], "file": x["file"]} for x in a.get("also", [])]
        devices[dev] = {"type": d["type"], "label": d["label"], "circuits": cs}
    menus = {typ: [{"id": mid, "parent": m.get("parent", ""), "label": m["label"], "source": m["source"]}
                   for mid, m in tree.items()] for typ, tree in side["menus"].items()}
    out = {"devices": devices, "menus": menus}
    if side.get("vendor_schemes"):
        out["vendor_schemes"] = {sid: {"label": s["label"], "document": s["document"]}
                                 for sid, s in side["vendor_schemes"].items()}
    if clists:
        out["vendor_code_lists"] = clists
    cformulas, ccurves, _ = _md.curves(side, msgs)
    if cformulas:
        out["curve_formulas"] = cformulas
    if ccurves:
        out["curves"] = ccurves
    subset = subset_files(msgs)
    if subset:
        out["subset_files"] = subset
    if alternates:
        out["alternates"] = alternates
    asked = _md.questions(side, msgs, resolved)[0]
    if asked:
        out["questions"] = asked
    out.update({
        "messages": out_msgs, "groups": list(groups.values()),
        "open": {"poll": open_poll, "range": open_range, "step": open_step, "value_labels": vprovisional},
    })
    if side.get("vendor_schemes"):
        out["open"]["vendor_codes"] = vopen
    if open_hyp:  # the messages whose meaning is a hypothesis (level NOT_YET_CONFIRMED)
        out["open"]["hypotheses"] = open_hyp
    return out


def counts(data):
    by_kind, by_device, by_poll = {}, {}, {}
    for m in data["messages"].values():
        by_kind[m["kind"]] = by_kind.get(m["kind"], 0) + 1
        by_device[m["device"]] = by_device.get(m["device"], 0) + 1
        p = f"{m['poll']} ({m['poll_basis']})" if m["poll"] else "none"
        by_poll[p] = by_poll.get(p, 0) + 1
    return by_kind, by_device, by_poll


