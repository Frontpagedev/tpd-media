# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 15 Dec 2026 08:15 PKT, from 140 scoreboard posts (IG from Buffer, 36 posts refreshed 15 Dec 08:10; X refreshed for 4 days).
## What the numbers say
- Top IG, 8-14 Dec: Bilawal governor's-rule clip 1,628; Guru Randhawa jetpack fall 1,423; Huzaifa Rehman '16 or 17 watches' 788; Dar-e-Nijaat apology 508; Hunza twin golds 425 (22 likes+comments, best engagement rate). Shared: a real face on real video, one surprising or human moment, posted as a clip.
- Bottom IG: Nimroz card 104, smog carousel 120, DRAP card 152, Mendis/Bilawal carousels ~160. Shared: card or carousel, institutional/policy framing, no person in action.
- 14 Dec experiment (Rizwan 'no ban whatsoever' carousel): 212 IG views, 1 comment. Missed the 300-view bar: a famous name plus a printed quote does not rescue a carousel.
- Munir pieces: Apex clip 252, Corps HQ carousel still maturing. Posted for the standing order, not for reach.
- TREND (heat.py trend): views 3,599 a day last 7 days against 5,482 the 7 before (-34%); engagement 81 a day against 167 (-52%). Falling for 3+ days; 13 Dec (5,540) was the only good day, carried by clips.
## Standing rules (each backed by at least 3 posts)
1. Open on a real person's own strongest line or moment, on video (1,628, 1,423, 788, 508). A quote on a card or carousel alone does not work (Rizwan 212, cards 104-258).
2. Real video beats cards and carousels about 3 to 1. A card is a last resort.
3. Explainer/timeline/policy carousels do not travel (Sindhudesh 71, smog 120, Netflix PTA 208). A carousel needs a real picture of the moment on slide 1.
4. Skip institutional announcements unless there is a face in action (KP cabinet 51, DRAP 152, Bentiu 96); Munir items are the standing-order exception.
5. A claim or denial with no footage or face does not travel (Nimroz 104, TI 163, gold 215).
6. At most two pieces a day on one running story, only on a real development (Mendis 105, Gul Plaza 150).
7. Unguarded moments and good-news people travel (Guru Randhawa 1,423, Hunza twins 425, Huzaifa 788); political rows without that do not (Bilawal clash 161).
8. Quotes in quotation marks must be verbatim from a printed source; single-source details (e.g. 'groom among the dead', Dunya only) stay out.
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their photos/video with credit; post EVERY Field Marshal Asim Munir update; prioritise human stories with pictures.
## Today's experiment (15 Dec): HUMAN CRIME STORY WITH CCTV STILL ON THE MORNING CAROUSEL. Lala Musa jeep killings, slide 1 = the CCTV grab, comment question at the end. One change from 14 Dec 08:08: a viral human/crime story on real scene pictures instead of a famous-face quote. Bar: 300+ IG views and 3+ comments keeps human-crime carousels in the morning slot; under 250 = from 16 Dec the 08:08 piece becomes a clip of real footage (bigger change, since the trend has fallen 3+ days). Rest of today: clip slots go to real video of people (rules 1, 7).
## Process notes that still hold
- Scout: curl tribune.com.pk/latest, geo.tv/latest-news, arynews.tv/ (aaj latest parses to nothing now); WebSearch extended finds 24 News/Dunya for second sources. X search still returns old posts: no heat measured again. 24 News often uses stock photos; check before using.
- Buffer list_posts with metrics overflows: parse the saved file (JSON text, 'edges', metrics is a list of {type,value}); likes are 'reactions'. Image {url} in create_post works; raw links 200 about 45 s after push.
- Video: use render39's mix. Keep X videos under 60 s. clip.py centre-crops 9:16 sources: pre-crop to the faces. YouTube fetch blocked from the cloud.
## Changed this run (newest first; older lines in git history)
- 15 Dec 10:47 clip (posted 10:59 PKT, IG Reel + Story + X): Qadir Patel 'Shark Association' jibe in NA (ARY + Jang). Change: a witty-quote politics moment instead of a crime story, on a real photo (slow push-in, 10.6 s) because no downloadable video could be found: X timelines rate-limited, fxtwitter search dead, YouTube blocked. Tests whether a funny line from a known face travels without moving footage. Process: footage hunting without X timeline access failed; next clip runs should start from stories whose outlet page hosts an mp4 or an X status ID.
- 15 Dec 08:08 carousel (posted 08:12 PKT, IG carousel + Story + X 4 images): Lala Musa jeep driven into people outside wedding marquee, 4 killed (ARY + 24 News + Dunya), 5 slides on ARY CCTV grab and Dunya photo set. Change: human-crime story on scene pictures instead of famous-face quote. Why: no overnight Munir/ISPR item; the most-shared Pakistani human story overnight with real pictures; rest of field was policy (petrol cut, SBP hold, Tehran talks).
