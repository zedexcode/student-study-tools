#!/usr/bin/env python3
import argparse, time
p=argparse.ArgumentParser(); p.add_argument("--focus",type=int,default=25)
p.add_argument("--break-min",type=int,default=5); a=p.parse_args()
for label,mins in [("Focus",a.focus),("Break",a.break_min)]:
    print(f"{label}: {mins} minutes"); time.sleep(mins*60); print(f"{label} done")
