# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 16 Dec 2026 08:25 PKT, from 148 scoreboard posts (IG from Buffer, 29 posts refreshed 16 Dec 08:15; X refreshed for 4 days).
## What the numbers say
- Top IG, 9-15 Dec: Guru Randhawa jetpack fall 1,459; Huzaifa Rehman '16 or 17 watches' 855; Imran Ismail wedding dance 651; Dar-e-Nijaat 530; Hunza twin golds 475 (score 22, best engagement). Shared: a real face in an unguarded, funny or proud moment, on moving video, posted as a clip.
- Bottom IG: Bakhtzada polio-guard carousel 19, Gansu quake carousel 127, Reko Diq reactions carousel 151, DRAP card 152, Karachi-numbers carousel 94, Harnai single 93. Shared: carousel/card/still, grim or institutional, no moving picture, no face in action.
- 15 Dec: Maryam GCU clip 308 (best of the day, a face on video); Lala Musa CCTV carousel 236/score 5 (experiment missed the 300 bar, under 250 by a hair); Patel 178, PSL video 191, Khairpur 149.
- TREND (heat.py trend): views 3,514 a day last 7 days against 5,235 the 7 before (-33%); engagement 76 a day against 159 (-52%). Falling 4+ days; only 13 Dec (5,835, three viral clips) broke out.
## Standing rules (each backed by at least 3 posts)
1. Open on a real person's own strongest moment, on video (1,459, 855, 651, 308). Quotes on cards/carousels do not travel (Rizwan 212, cards 93-258).
2. Real video beats cards and carousels about 3 to 1; a card is the last resort.
3. Explainer, roundup, data and reactions carousels do not travel (Karachi numbers 94, Reko Diq reactions 151, smog 120). A carousel needs a real picture of the moment or a face on slide 1.
4. Skip institutional announcements unless there is a face in action (DRAP 152, KP cabinet 51); Munir items are the standing-order exception.
5. A claim or denial with no footage or face does not travel (Nimroz 104, TI 163).
6. At most two pieces a day on one running story, only on a real development (PSL money 191 + 0 so far; Mendis 105).
7. Unguarded moments and good-news people travel (Guru Randhawa, Imran Ismail, Hunza twins, Huzaifa); grim security news on stills does not (Bakhtzada 19, Harnai 93, Khairpur 149).
8. Quotes in quotation marks must be verbatim from a printed source; single-source details stay out.
## From the editor: copy what travels on Pakistan Connect/ARY/Geo and use their photos/video with credit; post EVERY Field Marshal Asim Munir update; prioritise human stories with pictures.
## Today's experiment (16 Dec): THE NAMED FACE OF A SECURITY STORY. Pasni Coastal Highway attack carousel leads on the ISPR portrait of the martyred soldier (Sepoy Mushtaq, 25) plus a route map, instead of a scene grab or a policy frame, with a comment question. Bar: 250+ IG views and 3+ comments keeps 'named face' framing for security stories; under 150 = security stories go only to clip slots with real footage. Rest of today: clip slots go to real video of people in unguarded or proud moments (rules 1, 7); the 13 Dec mix (three such clips) is the only day this fortnight that beat last week.
## Process notes that still hold
- Scout: curl tribune.com.pk/latest, geo.tv/latest-news, arynews.tv/ for headlines; Geo article bodies need WebFetch on a WebSearch result URL (direct geo.tv links ask permission and time out), but geo.tv/assets/uploads/... images curl fine. X search returns old posts: no heat measured again. Wikimedia API rate-limited from the cloud.
- Buffer list_posts with metrics overflows: parse the saved file (JSON text, 'edges', metrics list of {type,value}; likes are 'reactions'); buffer_ig can be a list. Image {url} in create_post works; raw links 200 about 30 s after push. IG carousels sit in 'sending' for a minute.
- Maps: toolkit/geo/mapdata.provinces() works; the PAK_ADM*.geojson files are broken (GitHub error JSON).
- Video: use render39's mix. Keep X videos under 60 s. clip.py centre-crops 9:16 sources: pre-crop to the faces. YouTube fetch blocked from the cloud.
## Changed this run (newest first; older lines in git history)
- 16 Dec 08:08 carousel (posted 08:19 PKT, IG carousel 4 slides + Story + X 4 images): Pasni, Gwadar: militants fire on civilians and traffic on the Coastal Highway after a failed attack, 10 civilians killed, Sepoy Mushtaq martyred, 6 attackers incl. a woman killed (ISPR via Tribune + Geo + ARY; AFP via Gulf News). Change: a named face (ISPR portrait) on slide 1 of a security story, plus our own route map, instead of a scene grab. Why: the lead story on Geo, ARY and Tribune overnight; no overnight Munir/ISPR item on the army chief; no scene photos or video found (outlets used file photos). Lala Musa experiment scored 236 (<250), which by yesterday's note would make this slot a clip; the run order still specifies a carousel, so the editor is asked.
