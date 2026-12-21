# Posting through Buffer's website (fallback when the Buffer API allowance is used up)

Tested 21 Dec 2026 from the editor's chat. Works only from a session linked to the editor's Mac, through the
Claude desktop app's built-in browser, which is signed in to The Pakistan Daily's Buffer (channels ThePakDaily
and thepakdaily). The editor's Chrome is signed in to the Venezuela Tribune Buffer: never post from there.

1. Open https://publish.buffer.com/schedule and confirm the sidebar shows ThePakDaily / thepakdaily only.
2. "New Post" opens the composer with both channels selected. Deselect the one not wanted
   ("Deselect thepakdaily" / "Deselect @ThePakDaily").
3. Instagram: pick Post, Reel or Story BEFORE attaching media (a video attached while "Post" is selected fails).
4. Media: in the page, fetch the raw.githubusercontent.com URL (pin the commit hash), wrap it in a File with an
   explicit type (video/mp4, image/png), put it on `[role=dialog] input[type=file]` with a DataTransfer and
   dispatch "change". Wait for the thumbnails.
5. Type the caption in the first textbox, set the timing menu to "Now", press "Publish Now", check the Sent tab.
6. Log tweets of website stories in x_posted.json.
Posted this way on 21 Dec: 14 story tweets, the Swat glacier carousel (Instagram), its Story and the X post.
