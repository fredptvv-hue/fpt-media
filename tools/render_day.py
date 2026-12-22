#!/usr/bin/env python3
"""Render a day's Stories in the phone style from stories/plan/<date>.json.
Usage: python3 tools/render_day.py 2026-12-23 [preview]
Writes stories/daily/<date>/{why,fix,how,goal}.mp4 (or the Story's own "file"), and a sheet per Story in /tmp/fpt_sheets.
"preview" makes only the sheets, in seconds. Look at every sheet before posting."""
import json, os, re, subprocess, sys, tempfile, glob
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.dirname(here); date=sys.argv[1]; prev='preview' in sys.argv
plan=json.load(open(f"{root}/stories/plan/{date}.json")); js=f"{here}/phone/render.js"; sh="/tmp/fpt_sheets"; os.makedirs(sh,exist_ok=True)
for s in plan["stories"]:
    n=s["slot"].lower(); txt=json.dumps({k:v for k,v in s.items() if k!="file"},ensure_ascii=False)
    if re.search(r"[\u2013\u2014]| - |\bno fluff\b",txt,re.I): sys.exit(f"{date} {n}: dash or banned phrase")
    if "scenes" not in s: sys.exit(f"{date} {n}: old plain text format. Write it with scenes, see tools/STORIES.md")
    if s.get("clip") and not os.path.isdir(os.environ.get("FPT_CLIPS","")):
        f=f"{root}/stories/daily/{date}/{n}.mp4"
        if not os.path.exists(f): sys.exit(f"{date} {n}: uses gym footage but isn't rendered yet")
        subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-vf","fps=1/3,scale=360:-1,tile=4x1","-frames:v","1",f"{sh}/{date}-{n}.png"],check=True); print(f"{date} {n}: already rendered from gym footage, kept"); continue
    d=tempfile.mkdtemp(); j=f"{d}/s.json"; open(j,"w").write(json.dumps(s))
    subprocess.run(["node",js,j,f"{d}/p","x"],check=True,env={**os.environ,"PREVIEW":"1"})
    subprocess.run(["ffmpeg","-v","error","-y","-pattern_type","glob","-i",f"{d}/p_*.png","-vf","scale=360:-1,tile=4x1","-frames:v","1",f"{sh}/{date}-{n}.png"],check=True)
    if prev: continue
    out=f"{root}/{s.get('file') or f'stories/daily/{date}/{n}.mp4'}"; os.makedirs(os.path.dirname(out),exist_ok=True)
    dur=subprocess.run(["node",js,j,"x","dur"],check=True,capture_output=True,text=True).stdout.strip()
    subprocess.run([sys.executable,f"{here}/phone/beat.py",f"{date}-{n}",dur,f"{d}/b.wav"],check=True)
    subprocess.run(["node",js,j,out,f"{d}/b.wav"],check=True)
