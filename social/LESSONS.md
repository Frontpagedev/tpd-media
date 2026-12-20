# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 20 Dec 2026 08:25 PKT, from 176 scoreboard posts (IG from Buffer list_posts 20 Dec 08:05; X refreshed for 4 days).
## What the numbers say
- Top IG, 13-19 Dec: Lala Musa groom 2,032 (17 Dec 10:08); Munir Karachi ISPR video 1,853 (17 Dec); British groom 1,767 (+130,685 X views, 18 Dec); Randhawa jetpack 1,479; Jamshoro police clip 1,016. Shared: moving video of a real face doing or saying something, first line names the person and the moment, posted 10:00-15:00 PKT.
- Bottom IG: Fatima Sana single 49, Sarwar/Kohli clip 61, Qurban Lines carousel 100, milk single 127, petrol carousel 163. Shared: stills or talk with no action, prices/services, slots after 16:00 or at 08:00.
- 19 Dec international-crossover experiment: failed. Sarwar clip 61 IG/? X, Kasur video IG ERROR + 194 X, Kasur carousel 0 so far. Under the 300 bar: drop it.
- Munir: ISPR VIDEO travels (1,853, 515 X), ISPR stills do not (133-227). Always video when ISPR has it.
- TREND (heat.py trend): views 22,742/day last 7 days vs 3,205 (+610%), all from the one X spike; without the groom's X post 4,072/day vs 3,205 (+27%, up). Engagement 108/day vs 86 (+26%), but without the spike 73 vs 86 (-15%), and 19 Dec was the lowest day (52). Engagement falling 3 days on non-spike days: today changes the ask, not just the story.
## Standing rules (each backed by at least 3 posts)
1. Open on a real person's own strongest moment, on video (2,032, 1,767, 1,016, 1,853). Quotes on cards/carousels do not travel.
2. Real video beats stills about 6 to 1 (18 Dec) and 4 to 1 (11-17 Dec). A card is the last resort.
3. Explainer, service, price and data pieces do not travel (milk 127, petrol 163, winter break 145, Fatima Sana 49). A carousel needs a real picture of the moment on slide 1.
4. Skip institutional items and ceremonies unless there is a face in action (Mahfuz 188, D-8 177, BCCI 132); Munir items always post, as ISPR video where it exists.
5. A claim, denial or diplomatic follow-up with no footage of the person does not travel (Kasur envoy, Nimroz 104, BCCI 132).
6. At most two pieces a day on one running story, only on a real development.
7. Ordinary people first, wronged or remarkable (grooms, Jamshoro family); grim news on stills does not travel (Matiari 448/2 likes, Qurban Lines 100).
8. Quotes verbatim from a printed source; single-source details stay out, even attributed.
## Today's experiment (20 Dec): ASK THE READER. Single change: every piece today ends its caption (IG and X) with one direct, easy question to readers ("Is there an open manhole on your street?"). Story choice and format rules stay as above. Bar: IG comments average 3+ per post today (we average under 1) keeps it; 0-1 drops it. Morning carousel is the first test (viral Karachi cutout stunt, stills from a 50k-view X video).
## Process notes that still hold
- Scout: X WebSearch returns old posts; outlet articles embed the viral X post (DP linked @AbidiFactors) and fxtwitter /i/status/<id> works for heat. Fetch OK: express.pk/latest-news, geo.tv, dunyanews.tv/en/Pakistan, en.dailypakistan.com.pk/latest (curl --compressed), jang.com.pk/news/<id>. ISPR site returned nothing; ARY home empty to curl.
- BUFFER BUDGET IS THE BINDING LIMIT: 57 calls left at 20 Dec 08:15, resets ~24 Dec 19:00 PKT. At ~4 calls a piece that is ~14 pieces, under 2 days at 8 a day. Ration: skip get_post (fill x_url next morning), skip list_posts except the morning run; editor asked about buying credits.
- list_posts with metrics overflows: save to file and json raw_decode. Likes are 'reactions'. Image {url} in create_post works; raw links 200 about 25 s after push. Many old scoreboard entries do not match Buffer ids (NOMATCH) so their IG numbers stay as last written. Video: render39 mix; X videos under 60 s; clip.py centre-crops 9:16. Portrait 720x1280 stills need carousel fy ~0.3 to keep the face.
## Changed this run (newest first; older lines in git history)
- 20 Dec 08:08 carousel (posted 08:13 PKT, IG carousel 4 slides + image Story + X 4 images): Karachi Mahmoodabad, MQM-P MPA Muhammad Daniyal puts a cardboard cutout of Mayor Murtaza Wahab in an open manhole (Jang + Daily Pakistan; context Geo + Dunya). Change: first light/viral civic stunt carousel, stills from the viral video, caption ends on a reader question (today's experiment). Why: hottest measurable Pakistani item this morning (@AbidiFactors video 50,408 views, heat 134 from a 2.8k-follower account = travelling well past its base); no new Munir item overnight; Karachi American family robbed by fake police had only a file photo; tram and fuel-subsidy items are service pieces (rule 3).
