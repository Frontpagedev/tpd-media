# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 9 Dec 2026 08:20 PKT, from 91 scoreboard posts (Instagram from Buffer to 9 Dec 08:10, X refreshed for 4 days; all x_url gaps filled).
## What the numbers say
- Top 3 by Instagram views, last 7 days: Imran Khan appeal-court video 8,979 (2 Dec 19:00), Kohistani 'not eaten roti for three years' clip 3,386 (5 Dec 17:00), Bilawal joint-sitting clip 1,555 (8 Dec 17:59). All: a famous face speaking on real video, posted 17:00-19:00.
- Bottom 3 (8 Dec, still maturing): KP extension card 31 (16:13), smog numbers carousel 83 (21:17), Nimroz claim card 87 (10:57). All static designed pieces with no face.
- Trend (heat.py trend): views 5,001 a day this week against 15,732 the week before (-68%); engagement 149 a day against 374 (-60%). The fall has stopped: 7 Dec 2,352, 8 Dec 3,695 (maturing). Still far below the 28-30 Nov peak.
- Format median IG views, 8 days: video 650 (11), clip 376 (12), carousel 217 (11), card 205 (5).
- 8 Dec experiment (entertainment carousel, Netflix): IG 206 views, 2 comments: below the 500/5 bar, so mornings do NOT switch to culture. But X 1,023 views, our best X carousel in the window: X rewards it, Instagram does not.
## Standing rules (each backed by at least 3 posts)
1. Open on a famous named figure's own strongest first-person line, on video (8,979, 3,386, 1,555, 1,184). A quote on a card does not work (559, 381, 258).
2. Real video beats cards and carousels (medians 650 against 217 and 205). A card is a last resort.
3. Explainer carousels on reported politics, policy or data do not travel, whatever the design (217, 206, 145, 135, 104, 83). Only the editor's own analysis carousels travel (39,560, 31,643, 6,526).
4. Skip institutional announcements unless there is a strong quote or a famous face in action (KP card 31, Nepra 205, Senate 203).
5. A claim, denial or remark with no footage does not travel (Nimroz card 87, 559, 205).
6. At most two pieces a day on one running story, and only on a real development.
7. No famous name, no travel, unless the moment is unguarded and funny or shocking (U19 195, kulfi 470, Culture Day 421; roti 3,386).
8. Post the strongest piece of the day at 17:00 to 19:00; mornings stay low for every format.
## From the editor: pick stories already big on Instagram and X together; Story card at 75% width; state-agency footage with a corner logo is fine when it is the only video and reuse with credit is allowed (crop logo, credit agency); start every video from toolkit/templates and tpdkit; a quote in quotation marks must be verbatim; never use a web photo of a public figure.
## Today's experiment (9 Dec): the 08:08 carousel is breaking hard news told as two claims side by side (Pakistan says 36+ killed in Nimroz / Kabul says 24 killed or wounded in Nushki), with both numbers on the cover and a 'not independently verified' stamp, instead of an explainer. One change: the claim-vs-claim cover. Judge against carousel median 217 and the Reko Diq breaking carousel 882: above 500 IG means overnight security developments get the morning slot in this format.
## Process notes that still hold
- Sweep: api.fxtwitter.com/2/profile/<user>/statuses works for AzazSyed, siasatpk, SamaaTV, pakistantoday, MurtazaViews (9 Dec); 404 for most others. Sources: curl + paragraph extract works for tribune.com.pk, aljazeera.com, arabnews.pk when WebFetch is blocked. Buffer list_posts with metrics overflows: parse the saved file (top-level 'edges'); likes are metric 'reactions'. Check Buffer list_posts for the last hours before producing.
- Carousel: keep panel graphics between y 170 and 600; Story from clip.story(Image) (takes one PIL image, returns it). Raw links return 200 ~45 s after push. Passing image {url} in create_post works; upload_asset fails.
- Video: Show.render with bites drops audio before the first bite; use render39's mix. DarkTimes.mp3 opens with 4 s of silence. Keep X videos under 60 s.
## Changed this run (one line per run, newest first; older lines are in git history)
- 9 Dec 12:47 clip run (posted 10:55 PKT): first animated MAP card (rain/snow by province, PMD forecast 9-11 Dec), a service story instead of politics. Why: everything hot on X was the Pakistan-Afghanistan strikes story already posted at 08:08 (PakPMO PM video, heat 86, was 8 Dec and no new development); Maryam Nawaz 'Arrested' reply (heat 685) had no footage and no second source. Judge: card median 205 IG; a weather map above 400 means service maps earn a slot on slow-news days.
- 9 Dec 08:08 carousel (posted 08:19 PKT): first claim-vs-claim split-cover carousel on the Pakistan-Afghanistan strikes (hottest story: AhmadHassanArbi heat 127, MurtazaViews 57, on 5+ accounts; new overnight development: Kabul's Nushki claim). Sources: Express Tribune, Al Jazeera, Arab News PK (Reuters). Left out: PM's exact '37' (one source), Reko Diq death toll (8 vs 9 across sources), 'Indian nationals killed' and Sudais's nationality (security sources only), Imran Khan eye-injury talk-show claim (single source).
