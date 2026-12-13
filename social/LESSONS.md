# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 13 Dec 2026 08:25 PKT, from 123 scoreboard posts (Instagram from Buffer to 13 Dec 08:10, X refreshed for 4 days).
## What the numbers say
- Top 3 by IG views, 6-12 Dec: Bilawal governor's-rule clip 1,628 (8 Dec), Eisenkot 'Netanyahu is out' 1,293 (10 Dec, 21:20 PKT), Imran Ismail wedding dance 478 (12 Dec, unlogged, light) / kulfi 476. Shared: a famous face on real video, a surprising or light moment, one hard line up front, afternoon/evening post.
- Bottom 3: KP cabinet card 51 (8 Dec), Sindhudesh timeline carousel 71 (12 Dec 21:17), Bentiu UN-photo single 96 (12 Dec). Shared: institutional or explainer framing, no face in action, a 'how it got here' or pride angle nobody asked for.
- 12 Dec was our weakest day: all 7 logged pieces 71-209 IG; the only one over 250 was the light governor-dance clip (478). Morning carousels: Bilawal clash 118, Mir Raza 318, PTA 208.
- TREND (heat.py trend): views 2,754 a day, last 7 days against 14,345 the 7 before (-81%); engagement 76 a day against 355 (-79%). Falling 10 days running (12 Dec 848 views, still maturing): bigger changes continue.
## Standing rules (each backed by at least 3 posts)
1. Open on a famous named figure's own strongest line, on video (1,628, 1,293, 1,184). A quote on a card does not work (559, 218, 258).
2. Real video beats cards and carousels. A card is a last resort.
3. Explainer/timeline carousels on policy, regulation or politics do not travel (Sindhudesh 71, Netflix 154, smog 120, Hooker 145). A carousel needs a hard number or a named person's sharp line as slide 1.
4. Skip institutional announcements unless there is a strong line or a famous face in action (KP cabinet 51, DRAP 145, Bentiu 96).
5. A claim, denial or remark with no footage or face does not travel (Nimroz 104, TI 161, gold 155).
6. At most two pieces a day on one running story, and only on a real development.
7. Light, unguarded moments of famous people travel (roti 3,386; governor dance 478; kulfi 476; Culture Day 429). Political rows without that do not (Bilawal clash 118, Sindhudesh 71).
8. Famous-face video does best 17:00-21:30 PKT. A quote in quotation marks must be verbatim; when translations differ, paraphrase with attribution.
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their photos and video with credit; post EVERY Field Marshal Asim Munir update; prioritise human stories (crime, kidnapping, accidents) with pictures.
## Today's experiment (13 Dec): USEFUL YOUTH STORY + READER VOTE on the morning carousel. Punjab Apple laptops for students (Maryam Nawaz, blue/pink, 250,000 applicants) with the minister's own question 'MacBook Neo or Lenovo Core i7?' put to our readers on the last slide and in the caption. One change from 12 Dec 08:08: a light, wallet-and-youth story people tag friends on, instead of a political clash. Bar 300 IG views and 5+ comments = youth/benefit stories with a vote own the morning slot; under 150 = mornings need video. Rest of today: look for a light famous-face moment on video (rule 7) for an evening slot.
## Process notes that still hold
- Scout: curl tribune.com.pk/latest, english.aaj.tv/latest-news, geo.tv/latest-news, arynews.tv/ (homepage; /latest-news/ returns no links) in one go; then WebSearch extended for coverage. WebFetch on outlet URLs not returned by WebSearch needs approval and times out unattended: use curl. WebSearch x.com returns old posts; no heat measured this morning.
- Buffer list_posts with metrics overflows: parse the saved file (JSON text, 'edges'); likes are metric 'reactions'; stories have empty text. Log every piece (the 12 Dec governor-dance clip was never logged). Image {url} in create_post works; raw links 200 about 45 s after push.
- Video: use render39's mix. DarkTimes.mp3 opens with 4 s of silence. Keep X videos under 60 s. clip.py centre-crops 9:16 sources: pre-crop to the faces.
## Changed this run (one line per run, newest first; older lines are in git history)
- 13 Dec 08:08 carousel (posted 08:17 PKT): Punjab approves Apple laptops for students (ARY + ProPakistani + 24 News; also Daily Pakistan, Pakistan Observer, Dialogue Pakistan), 5 slides on DGPR Punjab/ARY and 24 News photos plus a ProPakistani image labelled illustrative, vote question on the last slide. Change: a youth/benefit story with a reader vote instead of a political clash. Why: most widely carried Pakistani story overnight with a famous face; no Munir update; funeral shooting in Allai (Tribune) had no pictures; Hina case skipped (no naming). Honhaar 178,000 scholarships left out (single independent source).
