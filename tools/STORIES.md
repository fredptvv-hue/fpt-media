# FPT daily Stories

Plans live in stories/plan/<YYYY-MM-DD>.json (4 Stories: WHY, FIX, HOW, GOAL).
Render a day: `python3 tools/render_day.py <date>` writes stories/daily/<date>/{why,fix,how,goal}.mp4.
Needs Poppins (Bold, Medium) and ffmpeg. If Poppins is missing, download the TTFs from
https://github.com/google/fonts/tree/main/ofl/poppins into tools/fonts/.
Public URL once pushed: https://raw.githubusercontent.com/fredptvv-hue/fpt-media/main/stories/daily/<date>/<slot>.mp4

Slots (UK time): WHY about 9am, FIX about 12:30pm, HOW about 4pm, GOAL LINE about 7:30pm.
Rules: no dashes, no gym names or location, nothing about Fred's personal life, monochrome only.

## Never reuse footage (Fred, 22 Dec 2026)
Never use a video clip that has already been used in content, not that week and not in the months after.
A new crop, speed or edit of the same clip still counts as reuse. Check this log first and add every clip once it is used.
If there is no unused clip, don't fall back on an old one: use animation or ask Fred for new clips.

| Clip | Used in |
| --- | --- |
| a7eaf6a7-c8e1-435a-ac0e-27859014d8d0.mp4 (burpees, yellow top, Google Drive) | 21 Dec "Train like an athlete", 22 Dec "Athletes train" |
| 3D barbell loading animation (tools/barbell) | 22 Dec "Everyone starts with the bar" |
