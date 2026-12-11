# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 11 Dec 2026 08:20 PKT, from 108 scoreboard posts (Instagram from Buffer to 11 Dec 08:09, X refreshed for 4 days).
## What the numbers say
- Top 3 by IG views, last 7 days: Kohistani 'not eaten roti for three years' clip 3,386 (5 Dec), Bilawal governor's-rule clip 1,621 (8 Dec), Naqvi-Bugti Quetta presser video 1,184 (5 Dec). Shared: a famous face speaking on real video, a surprising first-person line, afternoon/evening post.
- Bottom 3: KP cabinet card 41 (8 Dec), Nimroz claim card 97 (8 Dec), Karachi slogans carousel 143 (10 Dec 08:18). Shared: no face, designed or place-only visuals, institutional or public-order framing.
- TREND (heat.py trend): views 3,705 a day this week against 16,965 the week before (-78%); engagement 92 a day against 439 (-79%). Last 3 days 4,741 / 2,539 / 2,789 (10 Dec maturing): flat at the bottom, so a bigger change continues.
- 10 Dec: 9 pieces, every one between 143 and 226 IG views so far; all five experiments missed their bars (Karachi carousel 143 < 400, Netflix 154 < 300, hockey card 182 < 400, weather card 226 < 400, Pak-US video 148). More pieces again did not add reach; the ceiling without a famous face or a viral human drama is about 200.
- Format median IG views, 8 days: clip 302 (11), video 287 (9), card 208 (11), carousel 168 (16).
## Standing rules (each backed by at least 3 posts)
1. Open on a famous named figure's own strongest first-person line, on video (3,386, 1,621, 1,184). A quote on a card does not work (559, 218, 258).
2. Real video beats cards and carousels (medians 302/287 against 208/168). A card is a last resort.
3. Explainer carousels on politics, diplomacy, policy or regulation do not travel (Netflix 154, Hooker 145, Karachi 143, smog 120, Hooker-Munir 178).
4. Skip institutional announcements unless there is a strong quote or a famous face in action (KP cabinet 41, DRAP 145, Nepra 208).
5. A claim, denial or remark with no footage does not travel (Nimroz 97, TI 161, 'Arrested' 244).
6. At most two pieces a day on one running story, and only on a real development.
7. No famous face, no travel, unless the moment is unguarded and funny or shocking (roti 3,386; Culture Day 429; kulfi 476).
8. Famous-face video does best at 17:00 to 19:00 (rule 1 posts). Carousels do better at 08:08 than at 13:13/21:13 (morning median 243 over 6, other slots 154 over 9), so the morning keeps the day's strongest carousel. Only the editor's own analysis carousels have broken out (31.6k, 39.6k).
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their photos and video with credit (but see the 10 Dec sources order at the foot of SOCIAL_MANAGER.md: no private-TV footage, primary/wire first; the two conflict, asked the editor 11 Dec); post EVERY Field Marshal Asim Munir update; prioritise human stories (crime, kidnapping, accidents) with pictures; cards only as last resort; a quote in quotation marks must be verbatim.
## Today's experiment (11 Dec, the bigger change): STORY TYPE = a named human justice case the public already followed (Mir Raza Ali murder: brief_pk 32.5k views/563 likes, Prism thread 61.5k views earlier), with the victim's real face on every slide and an audience question in the caption. Bar: above 400 IG = followed human-justice cases with a face earn the morning slot; below 200 = mornings should carry only Munir updates and overnight breaking news.
## Process notes that still hold
- fxtwitter profile endpoint now returns 404 for every account (11 Dec): scout through WebSearch allowed_domains x.com, dawn.com/latest-news via WebFetch, then heat.py score on found URLs. Outlet og:images by curl work for Dawn, Tribune, Hum, Dialogue Pakistan.
- Buffer list_posts with metrics overflows: parse the saved file (top-level 'edges'); likes are metric 'reactions'. Passing image {url} in create_post works. Raw links return 200 about 40 s after push.
- Video: Show.render with bites drops audio before the first bite; use render39's mix. DarkTimes.mp3 opens with 4 s of silence. Keep X videos under 60 s.
## Changed this run (one line per run, newest first; older lines are in git history)
- 11 Dec 08:08 carousel (posted 08:13 PKT): first VICTIM-FACE HUMAN-JUSTICE carousel (Mir Raza family letter seeking removal of the investigating DSP; 5 slides on real photos of Mir Raza credited to Dialogue Pakistan, Express Tribune, Dawn; Dawn + Tribune for every line, DIG's reply left out as Dawn-only). Why: no overnight Munir update found; this was the freshest development on the most-followed human case on the watchlist; fuel-price cut and NCCIA call-centre raid had no face. Change from yesterday's 08:08: a person's face instead of a place, plus an audience question.
