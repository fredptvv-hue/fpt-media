#!/usr/bin/env python3
"""Render all four Stories for one day from stories/plan/<date>.json.
Usage: python3 tools/render_day.py 2026-12-23
Writes stories/daily/<date>/{why,fix,how,goal}.mp4 and a contact sheet per Story in /tmp/fpt_sheets."""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); root = os.path.dirname(here)
sys.path.insert(0, here)
from render_story import render
date = sys.argv[1]
plan = json.load(open(os.path.join(root, "stories", "plan", f"{date}.json")))
outdir = os.path.join(root, "stories", "daily", date); os.makedirs(outdir, exist_ok=True)
sheets = "/tmp/fpt_sheets"; os.makedirs(sheets, exist_ok=True)
for s in plan["stories"]:
    name = s["slot"].lower()
    out = os.path.join(outdir, f"{name}.mp4")
    secs = render(s, out)
    n = int(secs * 30)
    picks = "+".join(f"eq(n\\,{int(i*78+60)})" for i in range(len(s["lines"]) + (1 if s.get("end") == "consult" else 0)) if int(i*78+60) < n)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", out, "-vf", f"select='{picks}',scale=270:-1,tile=6x1", "-frames:v", "1", "-vsync", "0", os.path.join(sheets, f"{date}-{name}.png")], check=True)
    print(out, f"{secs:.1f}s", f"{os.path.getsize(out)/1e6:.1f} MB")
