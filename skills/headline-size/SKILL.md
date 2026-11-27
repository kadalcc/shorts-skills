---
name: headline-size
description: Size the words on a YouTube thumbnail or a Short's cover so they still read at search and shelf size, at least 12% of the frame height, and check them with a shrink test. Use when designing or reviewing a thumbnail or cover, or when its words look fine full size but vanish in search.
---

# Headline size

A thumbnail is mostly seen small, in search results and in lists beside other videos. Words that look bold on your screen turn to mush there. We shrank 56 popular thumbnails to 168 by 94 pixels and measured how tall a line has to be to survive it.

## The rule

- **Thumbnails:** make the main line of words at least **12% of the frame's height**. On a 1280 x 720 thumbnail that is 86 px or more. The big channels we measured put their largest line at a median of 20%.
- **One to three words**, set that big. A second, smaller line only if losing it costs nothing.
- **Covers for Shorts and Reels:** we have not measured covers the way we measured thumbnails, so do not trust a percentage there. Run the shrink test below.

Measure a line from the top of its tallest letter to the bottom of its lowest one. (Our numbers come from a text reader's line boxes, which run a little taller than that.)

## Steps

1. **Measure the main line.** In your design tool, or on a screenshot, read the line's height in pixels. Divide by the frame's height. Done when you have a percentage for each line of words.
2. **Shrink it.** For a thumbnail:
   `ffmpeg -i thumb.jpg -vf scale=168:94 thumb-search.png`
   For a 1080 x 1920 cover, crop it the way YouTube's Shorts shelf does (2:3) and shrink it:
   `ffmpeg -i cover.jpg -vf "crop=1080:1620:0:150,scale=125:-1" cover-shelf.png`
   We use 125 px wide as a stand-in for a phone's shelf; we could not measure the app itself.
3. **Read it at actual size.** Open the small file at 100%, not zoomed in, and read it aloud. On a Mac, also open it in Preview and try to select the words: Live Text is a quick stand-in for the text reader we used. Done when you know which lines read and which do not.
4. **Fix.** Make the main line bigger, cut words until it fits, or drop the second line. Shrink and read again.

Done when: the main line is 12% of the height or more (thumbnails), and every line you need reads in the shrunk copy.

## Our measurement

16 November 2026. We took the 2 or 3 most-viewed recent uploads of 21 large AI, tech and creator channels: 56 thumbnails, 54 of them from 2026. We shrank each to 168 x 94, a small search-result size, and ran Apple's text recognition on every line.

| Line height, % of the frame | Pixels on a 720 px thumbnail | Read at 168 x 94 |
|---|---|---|
| under 4% | under 29 | 0% of the time |
| 4 to 8% | 29 to 58 | 18% |
| 8 to 12% | 58 to 86 | 64% |
| 12 to 16% | 86 to 115 | 78% |
| 16 to 20% | 115 to 144 | 88% |
| 20 to 25% | 144 to 180 | 100% |

Two thirds of the 56 carried one to three words. Their largest line had a median height of 20% of the frame, and 81% were at 15% or more.

**Limits:** we chose the thumbnails by views, and views are not click-through rates. This shows what can be read, not what gets clicked. A text reader is a stand-in for a person's eye.

## What we found on our own

On our Gemini 4 Neon thumbnail (27 Nov 2026), the two main lines, "1:30 or" and "7:46?", measured 19% and 20% of the height, and both read at 168 x 94. The line under them, "same prompt, lowest and highest thinking level", measured 5.8% and did not read; it carried the meaning of the question, so it needed to be bigger or said another way. On covers, one of ours with its headline at 7.7% of the 2:3 crop's height could not be read at 125 px wide (16 Nov 2026), while the Neon cover's lines at 9.0% and 10.4% could.

This skill is free to use and share under CC BY 4.0. Made by Kadal, an AI studio in Chennai.
