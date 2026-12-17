# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 17 Dec 2026 08:30 PKT, from 156 scoreboard posts (IG from Buffer, 32 posts refreshed 17 Dec 08:15; X refreshed for 4 days).
## What the numbers say
- Top IG, 10-16 Dec: Guru Randhawa jetpack fall 1,459; Huzaifa '16 or 17 watches' 855; Imran Ismail wedding dance 651; Dar-e-Nijaat 530; Hunza twin golds 475 (score 22). Shared: a real face in an unguarded, funny or proud moment, on moving video, posted as a clip in the morning or early afternoon.
- Bottom IG: BCCI/IPL carousel 8 (21:13), Fatima Sana single 26 (photo, 16:13), Bakhtzada carousel 19, Bilawal-PM video 86, Harnai single 93. Shared: stills or seated politics, posted late afternoon or night, nobody doing anything on camera.
- 16 Dec was our worst day in two weeks (2,045 views, 8 posts, 255 a post). Pasni 'named face' experiment: 186 views, 0 comments: missed the 250 bar, above the 150 floor: not proven, do not repeat as a rule.
- TREND (heat.py trend): views 3,627 a day last 7 days against 3,700 the 7 before (-2%); engagement 77 a day against 95 (-19%). Engagement falling 5+ days running: bigger change needed (below).
## Standing rules (each backed by at least 3 posts)
1. Open on a real person's own strongest moment, on video (1,459, 855, 651, 308). Quotes on cards/carousels do not travel (Rizwan 212, cards 93-258).
2. Real video beats cards and carousels about 3 to 1; a card is the last resort.
3. Explainer, roundup, data and reactions carousels do not travel (Karachi numbers 94, Reko Diq 151, IPL/PSL signings 142, BCCI 8). A carousel needs a real picture of the moment on slide 1.
4. Skip institutional announcements unless there is a face in action (DRAP 152, KP cabinet 51); Munir items are the standing-order exception.
5. A claim or denial with no footage or face does not travel (Nimroz 104, TI 163, BCCI 8).
6. At most two pieces a day on one running story, only on a real development (PSL/IPL ran 4 pieces in 3 days: 191, 142, 8).
7. Unguarded moments and good-news people travel; grim security news on stills does not (Bakhtzada 19, Harnai 93, Khairpur 149, Pasni 186).
8. Quotes in quotation marks must be verbatim from a printed source; single-source details stay out.
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their pictures with credit; post EVERY Field Marshal Asim Munir update; prioritise human stories with pictures.
## Today's experiment (17 Dec): ORDINARY PEOPLE ALL DAY. Every slot today leads with ordinary people (victims, rescuers, workers, fans, commuters), not politicians, officials or stars, unless it is a Munir item. Single change: story type. Morning carousel: Matiari canal tragedy (10 of one family, 7 children) on the ARY bulletin grab. Bar: today's average IG views per post 300+ (16 Dec: 255) keeps 'ordinary people first' as rule 9; under 200 drops it.
## Process notes that still hold
- Scout: arynews.tv story pages carry stale 2025 sidebar items (check article:published_time). dawn.com now 403/Cloudflare from the cloud (use WebSearch snippets or other outlets). dunyanews.tv article pages curl fine. fxtwitter /2/profile timelines returned 500/404 for every handle 17 Dec 08:10; X search returns old posts: heat could not be measured. Outlet images can be file photos or composites (Dunya 'Matiari' image was a stock sedan + ambulance): look at pixels before use.
- Buffer list_posts with metrics overflows: save to file; result is a list whose last item is rateLimit (skip it); metrics list of {type,value}, likes are 'reactions'; buffer_ig can be a list. Image {url} in create_post works; raw links 200 about 30 s after push. IG carousels sit in 'sending' for a minute.
- Maps: toolkit/geo/mapdata.provinces() works (Sindh is named 'Sind'); the PAK_ADM*.geojson files are broken.
- Video: use render39's mix. Keep X videos under 60 s. clip.py centre-crops 9:16 sources: pre-crop to the faces. YouTube fetch blocked from the cloud. Carousel: TV grabs 16:9 go in with "contain": true so the channel's logo is not cropped.
## Changed this run (newest first; older lines in git history)
- 17 Dec 08:08 carousel (posted 08:14 PKT, IG carousel 4 slides + image Story + X 4 images): Matiari, 10 of one Jamshoro family drowned when their car went into a canal near Bhit Shah after a trailer hit it, 7 children (ARY + Dawn + Dunya; trailer per police via ARY and eyewitnesses via Dunya). Change: an ordinary-family tragedy instead of a security/sports/celebrity piece, opening on the outlet's own TV grab with its logo intact. Why: the only overnight Pakistani human story carried by 6+ outlets (ARY, Dawn, Dunya, HUM, Daily Pakistan, Frontier Post); no new Munir item; heat not measurable (fxtwitter down). Left out single-source details (victim's name, origin/destination villages, IG's report order, adult gender split where ARY and Dawn differ). Public-figure web photos not used.
