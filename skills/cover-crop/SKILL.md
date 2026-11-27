---
name: cover-crop
description: Lay out a 1080 x 1920 cover for a Short or Reel so its words and face survive YouTube's 2:3 Shorts shelf and Instagram's 3:4 grid and 4:5 feed crops, with an overlay and a crop test. Use when designing, choosing or checking a cover or custom thumbnail for a vertical video.
---

# Cover crop

You upload a tall cover, but people rarely see all of it. YouTube's Shorts shelf and Instagram's grid and feed each cut off the top and bottom. A headline or a face near the edges gets sliced.

## The crops (on a 1080 x 1920 cover)

| Where it shows | Shape | What stays |
|---|---|---|
| YouTube Shorts tab on desktop | 2:3 | y 150 to 1770 |
| Instagram profile grid | 3:4 | y 240 to 1680 |
| Instagram feed | 4:5 | y 285 to 1635 |

All three keep the full width. The tightest is Instagram's feed: y 285 to 1635.

**Our layout rule:** put every word, face and logo inside **x 90 to 990, y 320 to 1240**. That box is inside all three crops, and it also clears the feed's own buttons and caption when the cover is the video's first frame too. The 90 px side margins are our own choice. If your cover is a separate image and never the first frame, you may use the taller band y 285 to 1635.

`overlays/cover-crops-1080x1920.png` (and `.svg`) shows the three crops as dashed lines and our box in green. Lay it over your cover in your editor, then hide it before you export.

## Steps

1. **Lay the overlay on the cover.** Done when you can see which words, faces and logos fall outside the green box.
2. **Make the three crops** and look at each one:
   `ffmpeg -i cover.jpg -vf crop=1080:1620:0:150 yt-2x3.png`
   `ffmpeg -i cover.jpg -vf crop=1080:1440:0:240 ig-3x4.png`
   `ffmpeg -i cover.jpg -vf crop=1080:1350:0:285 ig-4x5.png`
   Done when no word, face or logo is cut in any of the three.
3. **Shrink the 2:3 crop to shelf size** and read it (see the headline-size skill):
   `ffmpeg -i yt-2x3.png -vf scale=125:-1 yt-shelf.png`
4. **Fix and repeat.** Move words and faces into the box; let only the background, a body or an object's base run into the edges.
5. **Remember the feed.** On Shorts, the feed plays the video and shows no cover. Make sure frame one carries the hook as well (see the first-frame skill).

Done when: every word, face and logo is whole in all three crops, and the main words read at shelf size.

## Where the numbers come from

- **YouTube's 2:3 shelf:** Kadal's measurement, 16 Nov 2026. On the desktop Shorts tab of 17 channels, 720 of 752 tiles were served at 405 x 608 pixels, a 2:3 cut from the middle. Matching pixels on 10 Shorts put the cut at 149 to 150 px at the top and bottom of a 1080 x 1920 frame. Desktop search showed either the full 9:16 frame or the same 2:3 crop. We could not measure the phone app.
- **Instagram's 3:4 grid and 4:5 feed:** Planoly, "Instagram Vertical Grid: Guide to New Format" (early 2025): the grid shows posts at 3:4 (1013 x 1350), and "When users scroll through the Reels feed, the view shifts to 1080x1350 (4:5)." https://planoly.com/blog/guide-to-instagrams-new-vertical-grid (read 27 Nov 2026). Planoly is a scheduling company, not Instagram; Instagram has not published these crops itself.
- **A stricter view:** vidIQ, a creator tools company, gives a safe window of about x 60 to 960, y 380 to 1540 for Shorts covers on phones (https://vidiq.com/blog/post/youtube-shorts-custom-thumbnails/, 5 Jun 2026). If you want to be safe there too, keep eyes at y 380 or lower.

## What we found on our own

Our Gemini 4 Neon cover (27 Nov 2026) kept its words, "NEON", "1:30 or 7:46?" and the Gemini mark, inside our box, so all three crops kept them whole, and the main words still read at 125 px wide. The photo of the person ran past x 990 on the right, which no crop cuts, so it was fine. The small line under the numbers did not read at shelf size.

This skill is free to use and share under CC BY 4.0. The overlay is MIT licensed. Made by Kadal, an AI studio in Chennai.
