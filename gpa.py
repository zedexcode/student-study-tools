#!/usr/bin/env python3
import argparse
POINTS={"A":4.0,"A-":3.7,"B+":3.3,"B":3.0,"B-":2.7,"C+":2.3,"C":2.0,"C-":1.7,"D":1.0,"F":0.0}
p=argparse.ArgumentParser(); p.add_argument("--courses",required=True,help='e.g. "A:3,B+:3"')
a=p.parse_args(); total=credits=0
for item in a.courses.split(","):
    grade,cr=item.split(":"); cr=float(cr)
    total+=POINTS[grade.strip().upper()]*cr; credits+=cr
print(f"GPA: {total/credits:.2f} over {credits:g} credit hours")
