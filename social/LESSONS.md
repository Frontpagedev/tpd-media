# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 10 Dec 2026 08:25 PKT, from 99 scoreboard posts (Instagram from Buffer to 10 Dec 08:10, X refreshed for 4 days).
## What the numbers say
- Top 3 by IG views, last 7 days: Kohistani 'not eaten roti for three years' clip 3,386 (5 Dec 17:00), Bilawal/joint-sitting governor's-rule clip 1,602 (8 Dec), Naqvi-Bugti Quetta presser video 1,184 (5 Dec). All: a famous face speaking on real video, afternoon/evening.
- Bottom 3: KP cabinet card 36 (8 Dec), Nimroz claim card 97 (8 Dec), Hooker-Shehbaz 'what we know' carousel 107 (9 Dec 21:13). All static designed pieces, no face, institutional or diplomatic.
- TREND (heat.py trend): views 3,595 a day this week against 17,328 the week before (-79%); engagement 90 a day against 436 (-79%). Last 3 days 2,800 / 4,644 / 2,165 (9 Dec maturing): falling, so a bigger change is due (below).
- 9 Dec: 8 pieces, the most in a day, and the lowest views per post (270). Every 9 Dec experiment missed its bar (claim-vs-claim carousel 164 < 500; diplomacy carousel 107 < 400; IHC video 197 < 1,000; TI card 139, DRAP card 139, 'Arrested' card 218, weather map 278, all < 400). More pieces did not mean more reach.
- Format median IG views, 8 days: video 360 (9), clip 316 (12), card 207 (9), carousel 164 (12).
## Standing rules (each backed by at least 3 posts)
1. Open on a famous named figure's own strongest first-person line, on video (3,386, 1,602, 1,184, 8,979 on 2 Dec). A quote on a card does not work (559, 218, 258).
2. Real video beats cards and carousels (medians 360/316 against 207/164). A card is a last resort.
3. Explainer carousels on reported politics, diplomacy, policy or data do not travel (164, 145, 127, 114, 107). Only the editor's own analysis carousels have travelled.
4. Skip institutional announcements unless there is a strong quote or a famous face in action (KP cabinet card 36, DRAP 139, Nepra 207).
5. A claim, denial or remark with no footage does not travel (Nimroz card 97, TI card 139, 'Arrested' card 218).
6. At most two pieces a day on one running story, and only on a real development.
7. No famous name, no travel, unless the moment is unguarded and funny or shocking (roti 3,386; Culture Day 429; kulfi 476).
8. Post the strongest piece of the day at 17:00 to 19:00; mornings stay low for every format.
## From the editor: pick stories already big on Instagram and X together; real pictures first (handouts, Wikimedia CC, our library; no web photos of public figures); Story card at 75% width; state-agency footage with corner logo only when it is the only video and reuse with credit is allowed; start every video from toolkit/templates and tpdkit; a quote in quotation marks must be verbatim.
## Today's experiment (10 Dec, the bigger change): STORY TYPE. The 08:08 carousel is a street-level city story (Karachi: 6 arrested over anti-Pakistan slogans and arson, MQM-P protests Saturday) with a real Commons photo of the actual place (Nishan-e-Pakistan, Sea View) on the cover and a number-led headline, instead of national diplomacy/security explainers. Judge against carousel median 164: above 400 IG means city public-order stories with a real place photo earn the morning slot. Clip and evening runs: only famous-face real video (rules 1, 2); if none, prefer one strong piece over a weak card.
## Process notes that still hold
- Sweep: fxtwitter profile endpoint now answers only for Dawn_News, PTIofficial, HamidMirPAK (10 Dec). Outlet pages by curl: tribune.com.pk/story/<id>, arynews.tv category pages (grep hrefs) work; dawn.com blocks curl. Buffer list_posts with metrics overflows: parse the saved file (top-level 'edges'); likes are metric 'reactions'.
- Wikimedia: download through i0.wp.com/upload.wikimedia.org/...?w=1800 (wsrv.nl returned 429). Passing image {url} in create_post works. Raw links return 200 ~45 s after push. Carousel panels between y 170 and 600; Story via clip.story(Image).
- Video: Show.render with bites drops audio before the first bite; use render39's mix. DarkTimes.mp3 opens with 4 s of silence. Keep X videos under 60 s.
## Changed this run (one line per run, newest first; older lines are in git history)
- 10 Dec 08:08 carousel (posted 08:18 PKT): first CITY PUBLIC-ORDER carousel (Karachi slogans/arson arrests: 3-incident timeline, 13/6/7 count, MQM-P protest map list, what we don't know), cover on a real Wikimedia photo of Nishan-e-Pakistan. Why: hottest post overall (Canada 'warns Pakistan' over interference, 101k views, heat 290) had only aggregator sources, so dropped; Karachi row was live (HamidMirPAK heat 43, 25k views) with a fresh development confirmed by Express Tribune + ARY. Left out: suspects' names, Sharjeel Memon's remarks (Tribune only), STP rally detail (ARY only).
- 9 Dec 21:13 carousel: first what-we-know diplomacy carousel (Hooker-Shehbaz) on a PM Office handout photo: 107 IG, below its 400 bar.
