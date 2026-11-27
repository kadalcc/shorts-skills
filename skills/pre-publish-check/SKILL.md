---
name: pre-publish-check
description: Run a pass or fail check on a finished short vertical video before it goes out: first line, frame one, captions, safe zones, nothing covering text, loudness, cover and AI labels. Use on an exported Short, Reel or TikTok just before upload, or to review someone else's.
---

# Pre-publish check

The checks we run on our own videos before they go out, written so you can run them by hand or with an agent. Most take a minute. You need the exported video, its script or captions, and its cover if it has one. The video commands use ffmpeg (free, ffmpeg.org).

## Steps

Mark each one pass or fail, with what you saw. Each step names the skill that has the detail.

1. **First line** (first-line). The first spoken sentence names the subject and what changed, or what you tested. It does not open on a date, a format label or a money figure.
2. **Frame one** (first-frame). `ffmpeg -i video.mp4 -frames:v 1 -update 1 frame1.png`. At phone size with the sound off, it shows the hook in words.
3. **Captions** (captions). Every caption is at most 20 characters a second, 42 characters a line and 2 lines.
4. **Safe zones** (safe-zones). Every word, face and logo sits inside the safe zone of each platform it goes to.
5. **Nothing over the words.** No transition, sticker, logo, progress bar or moving shape crosses words, numbers, logos or captions on any frame, and nothing comes within 32 px of the captions. Look at one frame a second on a single sheet:
   `ffmpeg -i video.mp4 -vf "fps=1,scale=180:-1,tile=8x8" -frames:v 1 sheet.png`
   The sheet holds 64 frames: for a video over a minute use `fps=0.5`, and over two minutes `fps=0.33`. Then scrub every transition at full size, because a sheet can miss a moment between its frames.
6. **Time to read.** Each line of on-screen text, besides the captions, stays up about half a second plus a third of a second for each word after it has finished arriving. No more than about 10 words on screen at once besides the captions; say the rest.
7. **Loudness.** Measure it:
   `ffmpeg -hide_banner -nostats -i video.mp4 -af ebur128=peak=true -f null - 2>&1 | tail -12`
   Read `I:` (integrated loudness) and `Peak:` (true peak). Pass when I is between -15 and -13 LUFS and the peak is -1.0 or lower. LUFS measures how loud the whole video sounds to a listener; true peak is the loudest instant, which must leave room so the platform's compression does not make it crackle.
8. **Cover and title** (headline-size, cover-crop). The cover's words read at shelf size and survive every crop. The title names the subject and the change, with the exact name and version.
9. **AI labels** (ai-disclosure). Every AI part has a decision per platform, and the labels are set at upload.
10. **Sources.** Every number said or shown in the video is in the description with its source and date.

Done when: all ten steps have a pass or a fail with the reason, and every fail has a fix written next to it.

## Why these limits

- **-14 LUFS:** YouTube, like Spotify, Amazon and TIDAL, evens out loudness at about -14 LUFS and turns louder uploads down, so a louder mix will not play louder (Production Expert, "Understanding Loudness Part 5", https://www.production-expert.com/production-expert-1/understanding-loudness-preparing-content-for-music-streaming-services, read 27 Nov 2026). YouTube does not publish the figure itself, and we found no published figure for Instagram or TikTok.
- **-1 dBTP:** "the True Peak Level of a programme shall not exceed −1 dBTP" (EBU R 128, 2020 edition, https://tech.ebu.ch/docs/r/r128v4_0.pdf, read 27 Nov 2026).
- **32 px, half a second plus a third a word, 10 words:** our own engine's checks, set after we watched our own early Shorts and found frames crammed with text and titles landing on numbers. People read about three words a second (BBC Subtitle Guidelines: 160 to 180 words a minute, https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/, read 27 Nov 2026).

## What we found when we ran it

On our Gemini 4 Neon Short (27 Nov 2026): loudness -14.1 LUFS with a true peak of -2.0, a pass. Nothing crossed any words on the sheet; our engine's own check had found 0 overlaps in all 1,678 frames. The first line passed. It failed on frame one, which showed only the word NEON and not the hook, and on captions, where 6 of 49 lines were over 20 characters a second. Those two fails line up with what YouTube Studio showed: most of the feed swiped it away, but those who stayed watched nearly all of it.

This skill is free to use and share under CC BY 4.0. Made by Kadal, an AI studio in Chennai.
