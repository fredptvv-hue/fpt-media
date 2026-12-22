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
