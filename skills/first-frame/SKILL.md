---
name: first-frame
description: Check and fix the first frame of a vertical video so it carries the hook and its words, because the Shorts feed plays the video and shows no thumbnail. Use before publishing a Short, Reel or TikTok, or when a video with a good first line still gets swiped away.
---

# First frame

On YouTube Shorts, almost every view starts in the feed, and the feed plays your video, not a thumbnail. There is nothing else to win the viewer first. So frame one does the thumbnail's job: it has to say what the video is about, in words, before anything moves.

## Steps

1. **Get frame one.** With ffmpeg:
   `ffmpeg -i video.mp4 -frames:v 1 -update 1 frame1.png`
   Or put your editor's playhead at 0:00 and export a still. Done when you have the image of the first frame itself, not one a second in.
2. **Look at it the way a viewer will.** Shrink it to phone size (about 360 px wide), sound off, and look for one second. Write down what you think the video is about. Done when you have that one sentence.
3. **Run the checks.**
   - **Words:** the hook's words are on frame one, fully drawn: not fading in, not typed halfway, not off screen.
   - **Same promise:** they match the first spoken line (see the first-line skill), or say the same thing in fewer words.
   - **One subject:** one thing to look at, large, not a busy scene.
   - **Readable:** the words read at phone size and sit inside the platform's safe zone (see the safe-zones skill).
   - **Not a warm-up:** frame one is not black, not a logo, not a series title alone, not an empty background waiting for its animation.
4. **Fix what fails.**
   - Start the hook's words fully visible at 0.00 s. Animate them after, not into place.
   - Cut the intro so the video opens on its best image.
   - If your cover image is stronger than frame one, make frame one look like the cover. On the feed, the cover is not shown.
5. **Check again** on the new export. Done when a stranger, shown frame one for one second with the sound off, can say the subject and the hook.

## Why frame one

- Shorts creator Jenny Hoyos, quoted on YouTube's own blog: "Thumbnails are not important because 99.9% of the views are coming from the Shorts feed… As far as channel marketing and branding, I think thumbnails are very important." It is one creator's figure, not a platform statistic, and in the same breath she says thumbnails still matter for the channel's branding. (YouTube Blog, "YouTube Shorts deep dive", 28 Jan 2025, https://blog.youtube/creator-and-artist-stories/youtube-shorts-deep-dive/, checked 21 Nov 2026.)
- Custom thumbnails for Shorts arrived in July 2026. They show on the home page and the channel page; "Most Shorts are still watched in the feed, where no thumbnail exists." (PPC Land, 26 Jul 2026, https://ppc.land/youtube-ends-2-year-wait-for-shorts-thumbnails-but-blocks-a-b-testing/, checked 21 Nov 2026.)

## What we saw in our own Shorts

- Our Gemini 4 Neon Short opened with a strong first line ("Gemini 4 Neon has four thinking levels. We timed them."), yet 75.6% of the people the feed showed it to swiped away. The 24.4% who stayed watched 98% of it on average (YouTube Studio, read 27 Nov 2026). Its frame one showed a neon sign spelling NEON and no other words. Its cover, which the feed never shows, carried the hook: "1:30 or 7:46?"
- Our creator tip on this subject put the whole tip on frame one in six words: "YOUR SHORT'S THUMBNAIL IS FRAME ONE." We checked it by reading the text layers fully on at 0.00 s and the first frame of the exported file (21 Nov 2026).

This skill is free to use and share under CC BY 4.0. Made by Kadal, an AI studio in Chennai.
