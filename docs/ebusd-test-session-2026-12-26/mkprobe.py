"""Generate the read-only probe file of the ebusd test session of 2026-12-26.

Two register reads (50 22) never seen while a burner runs, next to two established memory reads
(50 00: Operation, Outputs) and the status telegrams the boilers send by themselves; nothing here can write.
A second file for the hot-water push: registers 3 and 2575 of the manager and of the room unit, and the heat demand the
manager sends to boiler 1 by itself.
Run: python3 mkprobe.py <output folder>
"""
import sys

H = "# type,circuit,name,comment,QQ,ZZ,PBSB,ID,field,part,type,divider,values,unit,comment\n"
READS = [("5022", "d56f01", "r016f", 2), ("5000", "d103b203d501ed", "Operation", 4),
         ("5022", "617601", "r0176", 2), ("5000", "77012b", "Outputs", 2)]

lines = [f"r1,probe{zz},{name},raw,,{zz},{pbsb},{ident},value,s,HEX:{n},,,,"
         for pbsb, ident, name, n in READS for zz in ("08", "18")]
lines += [f"u,probe{zz},{name},raw,{qq},10,{pbsb},,value,m,HEX:{n},,,,"
          for zz, qq in (("08", "03"), ("18", "13")) for name, pbsb, n in (("Status", "500a", 13), ("Power", "0504", 3))]
with open(f"{sys.argv[1]}/k-burner-running.csv", "w") as f:
    f.write(H + "\n".join(lines) + "\n")

lines = [f"r1,probe{zz},{name},raw,,{zz},5022,{ident},value,s,HEX:2,,,,"
         for ident, name in (("e40300", "r0003"), ("9a0f0a", "r0a0f")) for zz in ("15", "35")]
lines.append("u,probe15,Demand,raw,10,03,0507,,value,m,HEX:9,,,,")
with open(f"{sys.argv[1]}/p-hot-water-push.csv", "w") as f:
    f.write(H + "\n".join(lines) + "\n")
