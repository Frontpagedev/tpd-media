# Lessons (read at the start of every run; the morning run rewrites this, 25 lines at most)
Last rewritten: 25 Dec 2026 08:15 PKT. IG refreshed from one Buffer list_posts (sent since 20 Dec, 15 scoreboard entries filled; 8 hand-posted pieces had edited hooks and did not match). X: heat.py own refreshed 0 (recent entries lack x_url). No backfill (scoreboard full). Buffer 30-day remaining 1,972.
## What the numbers say
- Top 3 IG: British groom clip 1,765 (+170k X, 18 Dec); Jamshoro family clip 1,012; Lahore cricket-ball beating clip 1,004 (20 Dec). Shared: real video of ordinary people in a real moment, line one names who and what, posted 10:00-15:00 PKT.
- Bottom 3 IG (feed, 20-24 Dec): Punjab sugar price carousel 162 (62 reach), Pakistan briefs diplomats 173, Reko Diq force majeure 155. Shared: institutional/statement items on stills or text, many hand-posted in a 07:50 batch.
- Shares stand out on two human/service pieces: Lahore maid-arson CCTV carousel 10 shares, women's ODI win 12 shares.
- TREND: IG feed views per post 20-24 Dec avg 278 (median 226) vs 11-17 Dec 325 (median 249): about -15%. heat.py trend says views +553%/day but that is the 18 Dec groom spike plus missing posted_ts; engagement score flat (79 vs 79/day). Falling 3+ days: change something bigger (below).
- Stories reach 12-27 people each: keep posting them (cheap) but never judge a piece by them.
## Standing rules (each backed by at least 3 posts)
1. Open on a real person's own strongest moment, on video (1,765, 1,012, 1,004). Quotes on cards/carousels do not travel.
2. Real video beats stills about 4 to 1. A card is the last resort.
3. Explainer, service, price and statement pieces do not travel (sugar 162, petrol 163, milk 127, diplomats 173). A carousel needs a real picture of the moment on slide 1.
4. Skip institutional items and ceremonies unless there is a face in action (Reko Diq 155, D-8 177, Mahfuz 187); Munir items always post, as ISPR video where it exists.
5. A claim, denial or follow-up with no footage of the person does not travel (Kasur envoy, Nimroz 104, BCCI 132).
6. At most two pieces a day on one running story, only on a real development.
7. Ordinary people first, wronged or remarkable (grooms, Jamshoro family, cricket-ball beating); grim news on stills does not travel (Matiari 448/2 likes, Qurban Lines 100).
8. Quotes verbatim from a printed source; single-source details stay out (today: designer name and outfit price were Pakistan Connect only); check every outlet photo is real and the right person, and caption older photos as such.
## Today's experiment (25 Dec): STORY TYPE AT 08:00. Single change: the morning carousel is a wedding/lifestyle picture story (Mahnoor Safdar's mehndi, close-up real photos) instead of politics or a ceremony. Tests whether the weak 08:00 slot is the story type or the hour. Bar: beat the 08:00 average (about 200 IG views) and the Sept nikah X post (798 views). If it loses, ask the editor again to move the carousel to 10:00-15:00.
## Process notes that still hold
- Buffer budget rule (SOCIAL_MANAGER.md): only create_post (3 per run); morning may do ONE list_posts with metrics, saved to file. Zapier is VT's, never. Lock file absent as of 25 Dec.
- Scout: X WebSearch returns old posts; outlet latest pages are the fast way in: express.pk/latest-news, dailypakistan.com.pk/latest, 24urdu.com/latest, dunyanews.tv/en/Pakistan, en.dailypakistan.com.pk/latest, thepakistanconnect.com (curl --compressed). Pakistan Connect article images can be wrong (mehndi story carried a smog photo).
- carousel.py: portrait photos zoom badly with cover; use contain:true. Image {url} in create_post works; raw links 200 about 25 s after push. Buffer returns no x_url: fill it in a later run via fxtwitter if possible.
## Changed this run (newest first; older lines in git history)
- 25 Dec 08:08 carousel (POSTED 08:12 PKT: IG carousel + Story + X): Mahnoor Safdar's mehndi at Jati Umra (Daily Pakistan + Pakistan Connect; schedule Dunya + Pakistan Connect), 5 slides from Daily Pakistan's photo set. Change: wedding/lifestyle picture story at 08:00 instead of politics. Why: no overnight Munir item (Christmas/Quaid Day results were Dec 2025), the day's most-shared picture story on Daily Pakistan and Pakistan Connect; Karachi family-of-three killing grim with no pictures; Swat 4.3 quake no pictures. No live heat numbers (X search stale, no ig_scout); proxy: Sept nikah posts drew 5,747 views (@fhzadran) and 798 (ours).
- 24 Dec 21:13 carousel (POSTED 21:24 PKT): Quaid 150 ceremony at the Pakistan Monument with Field Marshal Asim Munir and PM Shehbaz, 5 slides.
