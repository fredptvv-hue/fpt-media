# FPT daily Stories

This file is the current brief (Fred, 22 Dec 2026). Where a task prompt or an older plan disagrees with it, follow this.

## The angle
Online strength and conditioning coaching. Train like an athlete. Strength, performance or physique: the work changes your body and your mindset.
NOT the "busy person" angle, not generic motivation, not "your clothes fit better". Fred deleted a Story for that.

## The look: match 21 Dec
The reference is stories/2026-12-21-*.mp4. Two line headline, second line in a white box, a real visual underneath
(phone screen, or Fred's own unused footage), short copy, logo end card, its own beat. Black, grey and white only.
Never plain text on an empty background.

## How to make them
Plans: stories/plan/<YYYY-MM-DD>.json. `python3 tools/render_day.py <date> preview` makes sheets only, in /tmp/fpt_sheets. Without `preview` it writes stories/daily/<date>/{why,fix,how,goal}.mp4.
Each Story: {"slot","scenes":[{"top","box","screen":{"t","title","tag",...}}],"end":{...}}. Use 1 to 3 scenes. Copy an existing plan for the shape.
Screens: log (rows), bars (labels, vals, note), road (blocks), list (items), pick (items, on), vs (a, b), big (big, sub), chat (msgs).
Ends: WHY = line, FIX = tip (3 items), HOW = consult, GOAL = question.
Mark made up numbers and chats with the tag "Example". Never invent client results or reviews.
tools/render_story.py is the old plain text look. Don't use it.
Public URL once pushed: https://raw.githubusercontent.com/fredptvv-hue/fpt-media/main/stories/daily/<date>/<slot>.mp4

Slots (UK time): WHY about 9am, FIX about 12:30pm, HOW about 4pm, GOAL about 7:30pm. Only HOW sells.
Rules: no dashes, no gym names or location, nothing about Fred's personal life, never "no fluff", don't announce that he is going online only.

## Never reuse footage (Fred, 22 Dec 2026)
Never use a video clip that has already been used in content, not that week and not in the months after.
A new crop, speed or edit of the same clip still counts as reuse. Check this log first and add every clip once it is used.
If there is no unused clip, don't fall back on an old one: use animation or ask Fred for new clips.

| Clip | Used in |
| --- | --- |
| a7eaf6a7-c8e1-435a-ac0e-27859014d8d0.mp4 (burpees, yellow top, Google Drive) | 21 Dec "Train like an athlete", 22 Dec "Athletes train" |
| 3D barbell loading animation (tools/barbell) | 22 Dec "Everyone starts with the bar" |
| IMG_7319.mov (split jerk) | 23 Dec WHY |
| b3ccdf45fb3341ffa7da4c0102d61828.mov (heavy squat) | 24 Dec WHY |
| 58F2E942-BAC1-4E38-86C0-F32B72DD85ED.mov (hoodie on the bike) | 26 Dec WHY |
| copy_3BFF0BA8-A581-4384-87D1-A02967115D0E.mov (clean and jerk) | 27 Dec WHY |
| IMG_9519.mov (dumbbell snatch) | 28 Dec WHY |
| IMG_5759.mov (dumbbell bench) | 29 Dec WHY |
| IMG_6121.mov (sandbag squat) | 30 Dec WHY |
| IMG_5748.mov (hoodie, plank rows) | 31 Dec WHY |
| IMG_6173.mov (press ups on plates) | 1 Jan WHY |
| 8751b4a765e44f0e85ccc4126de3f016.mov (ab rollout) | 2 Jan WHY |
| 24d14b1590da447eb91f9715d72eb791.mov (wall balls) | 3 Jan WHY |

## Gym footage library
102 clips on Fred's Mac in /Users/frederickamankwa/Downloads/FPT, only reachable when the Mac is on. Raw clips never go in this repo (it's public), only finished Stories.
WHY Stories from 23 Dec to 3 Jan (not 25 Dec) are already rendered in stories/daily/<date>/why.mp4. render_day.py keeps them and makes the other three.
Good unused clips of Fred alone, no gym name in shot: IMG_5761 (barbell curl), IMG_5765 (tricep pushdown), IMG_5730 (calf raise), IMG_5741 (cable tricep), IMG_5857 (curl).
Many others show the gym name (GPN, Fitness Project) or other people. Crop or mask the name, and don't use clips where someone else is the subject.
To add footage: put a trimmed clip in a local folder, set FPT_CLIPS to it, and give the Story "clip":{"src","cuts":[[start,x,y,width] per scene],"mask","speed","bright"} with scenes of top, box and an optional sub. Coordinates are in 1080x1920.

## If a push is refused
Call add_repo (owner fredptvv-hue, repo fpt-media, access push), then push again. Each new session may need this once.
