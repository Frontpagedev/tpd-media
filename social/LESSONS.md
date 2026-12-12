# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 12 Dec 2026 08:20 PKT, from 115 scoreboard posts (Instagram from Buffer to 12 Dec 08:09, X refreshed for 4 days).
## What the numbers say
- Top 3 by IG views, 5-11 Dec: Kohistani 'not eaten roti for three years' clip 3,386 (5 Dec), Bilawal governor's-rule clip 1,628 (8 Dec), Naqvi Quetta presser video 1,184 (5 Dec). Shared: a famous face speaking on real video, a surprising line, big running story, afternoon/evening post.
- Bottom 3: KP cabinet card 51, Nimroz claim card 104, smog carousel 120 (all 8 Dec). Shared: no face, designed or place-only visuals, institutional or data framing.
- TREND (heat.py trend): views 3,853 a day this week against 16,048 the week before (-76%); engagement 94 a day against 427 (-78%). Last 3 days 2,622 / 3,270 / 2,388 (11 Dec maturing): flat at the bottom for 6 days, so bigger changes continue.
- 11 Dec: 7 pieces, 132 to 302 IG. Only the UNSC carousel (302, verbatim warning + hard number) cleared its bar (300). Mir Raza victim-face carousel 286 (bar 400: missed, but above the 200 floor), Wasim Akram clip 240 (bar 400), Gul Plaza 226, video 161, gold 155, tram 132 (maturing).
- Format median IG views, 5-11 Dec: clip 270 (10), video 268 (8), card 204 (11), carousel 187 (17).
## Standing rules (each backed by at least 3 posts)
1. Open on a famous named figure's own strongest line, on video (3,386, 1,628, 1,184). A quote on a card does not work (559, 218, 258).
2. Real video beats cards and carousels (medians 270/268 against 204/187). A card is a last resort.
3. Explainer carousels on policy, regulation or data do not travel (Netflix 154, smog 120, Karachi 143, Hooker 145). A carousel needs a hard number or a named person's sharp line as slide 1 (UNSC 302, Reko Diq 882).
4. Skip institutional announcements unless there is a strong line or a famous face in action (KP cabinet 51, DRAP 145, Nepra 208).
5. A claim, denial or remark with no footage or face does not travel (Nimroz 104, TI 161, gold 155).
6. At most two pieces a day on one running story, and only on a real development.
7. No famous face, no travel, unless the moment is unguarded and funny or shocking (roti 3,386; Culture Day 429; kulfi 476).
8. Famous-face video does best at 17:00 to 19:00. Mornings keep the day's strongest carousel. A quote in quotation marks must be verbatim; when outlets' translations differ, paraphrase with attribution.
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their photos and video with credit (the top standing order wins over the 10 Dec no-private-TV note); post EVERY Field Marshal Asim Munir update; prioritise human stories (crime, kidnapping, accidents) with pictures.
## Today's experiment (12 Dec): FAMOUS FACE + CLASH on the morning carousel. The morning's biggest political row (Bilawal: referendum on new provinces = accepting dictatorship), with his face on every slide (interview stills) and a two-option question (referendum or Parliament?). One change from yesterday's 08:08: a famous politician's position in a live coalition row instead of a victim's justice case. Bar 350 IG = famous-face clashes own the morning slot; under 250 = mornings need video, not carousels. Clip runs today: find the interview's video and clip his strongest 60 s (rule 1).
## Process notes that still hold
- Scout: curl tribune.com.pk/latest, english.aaj.tv/latest-news, geo.tv/latest-news, arynews.tv/latest-news/ (href grep) in one go; then WebSearch extended for a story's coverage. WebSearch allowed_domains x.com returns weeks-old posts: do not rely on it for heat. fxtwitter profile endpoint 404s.
- Buffer list_posts with metrics overflows: parse the saved file (JSON text, top-level 'edges'); likes are metric 'reactions'; scoreboard buffer_ig can be a list. Passing image {url} in create_post works. Raw links return 200 about 40 s after push.
- Video: use render39's mix (Show.render with bites drops early audio). DarkTimes.mp3 opens with 4 s of silence. Keep X videos under 60 s. clip.py centre-crops 9:16 sources: pre-crop to the faces.
## Changed this run (one line per run, newest first; older lines are in git history)
- 12 Dec 08:08 carousel (posted 08:12 PKT): Bilawal says a referendum on new provinces would mean accepting dictatorship and the PPP was not consulted (ARY + Geo + Aaj + Dawn), 5 slides on interview stills/photos credited to Dawn, HUM, Tribune, Geo, ARY, question 'referendum or Parliament?'. No overnight Munir update found. Change: famous face in a live coalition row instead of a victim's justice case; bar 350 IG. Rejected: IMF $1.2bn tranche (Tribune + Geo, no face, rule 4), Khawaja Asif 'PPP blackmail' charge (Tribune only this morning), Tank traffic policeman who helps the poor (ARY only), Karachi crane collapse (ARY only). Why our best posts worked: a famous face's own surprising words on real video.
