---
name: captions
description: Check burned-in captions on a short vertical video for reading speed, line length, time on screen and placement, and fix the ones people cannot read. Use when adding or reviewing captions on a Short, Reel or TikTok, or when you have an SRT or VTT file to check.
---

# Captions

Many people watch with the sound off, so the captions carry the video. A caption that flies past or hides under the app's buttons is lost. The fix is a sum you can do by hand: characters divided by seconds on screen.

## The limits

| What | Limit | Source |
|---|---|---|
| Reading speed | 20 characters a second at most; 17 for children's videos | Netflix |
| Line length | 42 characters at most | Netflix |
| Lines | 2 at most | Netflix |
| Time on screen | about 0.3 seconds a word at least | BBC |
| Gap | 32 px or more between the captions and any other words, logos or cards | Kadal's own check |

Characters are counted the way subtitle tools count them: letters, spaces and punctuation, but not line breaks.

## Steps

1. **Get the captions as a file.** Export SRT or VTT from your editor or caption tool. If you only have the video, write each caption with its start and end time by hand. Done when every caption has text, a start and an end.
2. **Check each caption.** Run `python3 check_captions.py captions.srt`, or do the sum by hand: characters ÷ seconds on screen. Add `--kids` for the 17 a second limit, and `--follows-voice` if your captions light each word as it is spoken (then the 0.3 seconds a word minimum does not apply, since each line lasts as long as it takes to say). Done when every caption has a speed, and every one over a limit is listed.
3. **Fix what is over a limit.** Which fix depends on how your captions appear:
   - **A line at a time, like subtitles:** split a long caption in two and give each half its own time; cut words that repeat what is on screen; hold the line until the next one starts.
   - **Each word lit as it is spoken:** the line's speed is the narrator's speed. Splitting will not help. Slow the voice at that point, add a short pause, or say it in fewer words. Show the line a little before its first word, and keep it up until the next line arrives.
4. **Check where they sit.** Look at frames with captions under the safe-zone overlay (see the safe-zones skill). Captions must stay out of the bottom area where the app prints the username and caption, and off the subject's face. Nothing else on screen may come within 32 px of them. Done when no caption touches a shaded area, a face or another piece of text on any frame.
5. **Show whole words.** Show each word whole; do not type it in letter by letter. If you light words, light the one being spoken.

Done when: no caption is over 20 characters a second (17 for children), no line is over 42 characters, none has more than 2 lines, and none sits under the app's buttons or within 32 px of other text.

## Why these numbers

- **Sound off:** in a 2019 survey by Verizon Media and Publicis Media, 69% of US consumers said they watch video with the sound off in public places, and 80% said they are more likely to watch a video to the end when it has captions. (Reported by 3Play Media, April 2019, https://www.3playmedia.com/blog/verizon-media-and-publicis-media-find-viewers-want-captions/.)
- **20 characters a second, 42 a line, 2 lines:** Netflix, English (USA) Timed Text Style Guide, sections I.2, I.10 and I.14. https://partnerhelp.netflixstudios.com/hc/en-us/articles/217350977-English-USA-Timed-Text-Style-Guide (read 27 Nov 2026). These are for subtitles in films and series; they are the best public limits we know for captions people read on a phone.
- **0.3 seconds a word:** BBC Subtitle Guidelines, section 4 Timing: "160-180 words per minute ... a minimum period of around 0.3 seconds per word". https://www.bbc.co.uk/accessibility/forproducts/guides/subtitles/ (read 27 Nov 2026).
- **32 px gap:** our own engine fails any frame where a caption comes within 32 px of other readable text. We added the check after a title in one of our Shorts landed on top of the last scene's numbers (16 Nov 2026). It is our rule, not a platform's.

## What we found in our own captions

We ran this check on our Gemini 4 Neon Short (27 Nov 2026). Its captions light each word as it is spoken, four words a line at most; we rebuilt the lines from the narration's word times the way our engine groups them. Of 49 caption lines, 6 were over 20 characters a second, the fastest at 28.6 ("the first time", in 0.49 s). The median was 15.2. Every fast line was a place where the narrator sped up, so the fix there is in the voice, not the caption.

This skill is free to use and share under CC BY 4.0. The script is MIT licensed. Made by Kadal, an AI studio in Chennai.
