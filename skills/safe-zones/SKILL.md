---
name: safe-zones
description: Show where YouTube Shorts, Instagram Reels and TikTok cover a 1080 x 1920 vertical video with their buttons, names and captions, with drop-in overlays, and check a video's words against them. Use when placing text, captions, faces or logos in a vertical video, or when checking a finished one.
---

# Safe zones

Each app prints its own buttons, your username and your caption on top of your video. Anything under them is hidden. The platforms publish where these sit for ads, which play in the same full-screen feed as everyone's posts. These are the best public numbers there are.

## The numbers (pixels on a 1080 x 1920 frame)

How far in from each edge the app's own layer reaches. Keep words, faces and logos inside.

| Platform | Top | Bottom | Left | Right | Also covered |
|---|---|---|---|---|---|
| YouTube Shorts | 288 | 672 | 48 | 192 | |
| Instagram Reels | 269 (14%) | 672 (35%) | 65 (6%) | 65 (6%) | |
| TikTok | 240 | 660 | 120 | 120 | the button column: x 780 to 960, from y 840 down |
| **All three at once** | **288** | **672** | **120** | **192** | **TikTok's buttons: x 780 to 888, from y 840 down** |

For one video posted everywhere, the clear box is x 120 to 888 and y 288 to 1248, with its lower right corner (x 780 and up, y 840 and down) cut out. That is 768 by 960 pixels less the corner.

## The overlays

`overlays/` holds a transparent 1080 x 1920 PNG and SVG for each row above: the covered parts shaded red, the clear area outlined in green. Change a number in `zones.json` and run `python3 make_overlays.py` to make them again.

## Steps

1. **Pick the overlay** for where the video will go, or `all-three` if it goes everywhere.
2. **Put it on the top track** of your editor (CapCut, Premiere Pro, Final Cut Pro, DaVinci Resolve, Canva) at full frame size. Keep every word, face and logo inside the green line while you edit. Hide or delete the overlay before you export.
3. **Check the finished file.** Lay the overlay over a frame from each scene with words:
   `ffmpeg -ss 2 -i video.mp4 -i overlays/all-three-1080x1920.png -filter_complex overlay -frames:v 1 check-2s.png`
   Change `-ss 2` to each scene's time. Done when no word, number, face or logo touches a shaded area on any of them.
4. **If your video is not 1080 x 1920,** scale the numbers: multiply each by your width ÷ 1080.

Done when: every frame with words has been checked against the overlay for each platform the video goes to, and nothing readable sits in a shaded area.

## Where the numbers come from

- **YouTube Shorts:** Google Ads Help, "Use square and vertical video to engage mobile customers", section "Safe zones for vertical video ads on YouTube", its 1080x1920 diagram. https://support.google.com/google-ads/answer/9128498 (read 27 Nov 2026).
- **Instagram Reels:** Meta Ads Guide, Instagram Reels video: "Consider leaving at least 14% of the top, 35% of the bottom, and 6% on each side of your asset free from text, logos, or other important creative elements." https://www.facebook.com/business/ads-guide/update/video/instagram-reels (read 27 Nov 2026). The pixels are those percentages of 1080 x 1920, rounded.
- **TikTok:** TikTok publishes its safe zone as downloadable files on its ads help pages, and says the safe zone shrinks as the ad's caption gets longer (https://ads.tiktok.com/help/article/tiktok-auction-in-feed-ads). We could not open those files from our network. The numbers above are Socialync's reading of TikTok's file, with the width of the button column measured by Socialync (https://www.socialync.io/tools/safe-zones/tiktok, a vendor's page, read 27 Nov 2026). Treat the TikTok row as the least certain.
- Ordinary posts have the same buttons as ads, but a long caption of your own can push the bottom area higher. Keep text further up when your caption runs to several lines.

## What we found in our own video

We laid the overlays on our Gemini 4 Neon Short (27 Nov 2026). On Shorts and Reels, where it was posted, every word sat inside the green line, but the caption box's top edge sat at y 289, one pixel inside YouTube's 288 line. The letters of the date tag, "Gemini 4, 18 Nov 2026", started at x 110, so on TikTok they would cross its 120 px side margin.

This skill is free to use and share under CC BY 4.0. The overlays and script are MIT licensed. Made by Kadal, an AI studio in Chennai.
