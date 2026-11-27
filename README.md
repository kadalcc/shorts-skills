# Shorts skills

Nine checks and how-tos for people who make Shorts, Reels and TikToks with AI. Each one is a skill: a short set of steps that an AI agent can follow on your script or video, or that you can follow yourself. They tell you what to fix, not just what is wrong.

Every number in them is either something we measured on our own videos, with how and when, or a published rule from a platform or a standards body, with its link and the date we read it.

## Who it is for

Anyone making short vertical videos for YouTube Shorts, Instagram Reels or TikTok with help from AI: an AI voice, AI help with the script, AI pictures or music, or your own editing code. You do not need to code to use them.

## The skills

| Skill | What it does for you |
|---|---|
| [first-line](skills/first-line/SKILL.md) | Rewrites your script's first sentence so it names the subject and what changed. |
| [first-frame](skills/first-frame/SKILL.md) | Makes frame one carry the hook in words, because the Shorts feed shows no thumbnail. |
| [captions](skills/captions/SKILL.md) | Checks caption speed, length and placement, with a checker for SRT and VTT files. |
| [safe-zones](skills/safe-zones/SKILL.md) | Where Shorts, Reels and TikTok cover your frame, in pixels, with overlays for your editor. |
| [headline-size](skills/headline-size/SKILL.md) | Sizes thumbnail and cover words so they still read when shrunk to search size. |
| [cover-crop](skills/cover-crop/SKILL.md) | Lays out a cover that survives YouTube's and Instagram's crops, with an overlay. |
| [trend-to-short](skills/trend-to-short/SKILL.md) | Turns a trend into a Short that is yours, built on one thing you measured. |
| [ai-disclosure](skills/ai-disclosure/SKILL.md) | Which AI labels YouTube, Instagram and TikTok ask for, part by part. |
| [pre-publish-check](skills/pre-publish-check/SKILL.md) | A ten-step pass or fail check on the finished video, just before upload. |

## How to use them

### With Claude Code

Copy the skill folders into your project's `.claude/skills/` folder, or into `~/.claude/skills/` to have them in every project:

```sh
git clone https://github.com/kadalcc/shorts-skills
mkdir -p .claude/skills
cp -r shorts-skills/skills/* .claude/skills/
```

Then ask in plain words, for example "check the captions in captions.srt" or "run the pre-publish check on final.mp4". Claude Code picks the right skill from its description.

### With other agents

Any agent that reads skill folders (a folder with a `SKILL.md` file that starts with a name and a description) can use them as they are. If yours does not, point it at the file: "Follow skills/captions/SKILL.md on captions.srt."

### As a prompt in any chat

Open a `SKILL.md`, copy all of it into a chat with any AI model, then paste your script or captions, or attach a frame. The model does the thinking; you run any command the steps ask for.

### What you need

- Nothing for the writing skills (first-line, trend-to-short, ai-disclosure).
- [ffmpeg](https://ffmpeg.org) for the checks on video files.
- Python 3 for the caption checker and the overlay maker. No extra packages.
- The overlays are ready-made PNG and SVG files; you only need Python to change them.

## Where the numbers come from

- **Our own:** Kadal's Shorts and Reels from 1 to 27 November 2026, with views read on 27 November; and our measurements of 56 popular thumbnails and 752 Shorts covers on 16 November 2026. These are small numbers from a young channel. Where they show a pattern rather than proof, the skill says so.
- **Published:** Google, Meta and TikTok's own pages, Netflix's and the BBC's caption guides, the EBU loudness standard and a few others, each with its link and the date we read it.

Apps change. Each skill gives the date its facts were read; check anything older than a few months.

## Made by Kadal

Kadal is an AI studio in Chennai. We make short videos with our own engine, and these are the checks we run on them before they go out. Two other things we make:

- [Kadal Deck](https://deck.kadal.cc): build a presentation, rehearse it and give it.
- [Kadal Store](https://store.kadal.cc): sound effects and music for videos.

## Licence

- The words (every `SKILL.md` and this README) are under [CC BY 4.0](LICENSE-CC-BY-4.0.txt): share and adapt them, even for paid work, as long as you credit Kadal.
- The code and overlay files (`*.py`, `zones.json` and the `overlays/` folders) are under the [MIT licence](LICENSE).
