# OOTD Dance Video Affiliate Skills

Three skills for Claude that produce fashion affiliate content with an AI model:
an original character, outfits chosen from sales data, and a 15-second vertical
dance video made with Seedance 2.6 on Higgsfield.

This is not an official Higgsfield or Anthropic product. It is a working recipe
recorded from a real production run in December 2026.

The skill instructions are written in Indonesian, with all generation prompts in
English. You can talk to Claude in either language.

## What's inside

| Step | Skill | What it does | Output |
| --- | --- | --- | --- |
| 1 | [`ootd-character`](skills/ootd-character/SKILL.md) | Numbered face candidates, your pick, an optional three-panel character sheet | A face image that is reused as the reference for all content |
| 2 | [`ootd-outfit`](skills/ootd-outfit/SKILL.md) | Research on best-selling outfits per market, a look list per character, look previews | A sourced research document and images of the character wearing each look |
| 3 | [`ootd-dance-video`](skills/ootd-dance-video/SKILL.md) | Opening frame, choreography prompt, Seedance 2.6 render, frame checks, 4K | A 9:16, 15-second, single-take dance video |

Each skill works on its own, but the output of one is the input of the next.

## What you need

- **Claude with the Higgsfield connector** connected, and Higgsfield credits. All
  images and videos are generated through that connector.
- **Your own audio.** The video skill does not find or generate music. Bring one
  audio or video file per video (mp3, m4a, wav, mp4), at least 15 seconds long,
  from a track you are allowed to use for promotional content.
- **Real products** for videos that link to an item: the product photo and your
  affiliate link. Looks from the outfit skill are previews of a product type.
- For the scripts in the video skill: Python 3 with numpy and Pillow, plus ffmpeg.
  Claude's working environment usually has all of them.

## Install

### Claude app (web or desktop)

1. Download the ZIP files from [`dist/`](dist): `ootd-character.zip`,
   `ootd-outfit.zip`, `ootd-dance-video.zip`.
2. Open the Plugins page in Claude, choose Add, then Upload plugin, and upload the
   three ZIPs one at a time.
3. Make sure all three are turned on.

The same Add menu usually offers Add marketplace; entering this repository there
installs all three as one plugin. Menu names and available options vary by plan
and organization settings. Official guide:
[Plugins on claude.ai](https://claude.com/docs/plugins/overview).

### Claude Code

As a plugin, from inside a Claude Code session:

```text
/plugin marketplace add davidalfasunarna/ootd-dance-video-affiliate-skills
/plugin install ootd-affiliate@ootd-dance-video-affiliate-skills
```

Or copy the folders:

```bash
git clone https://github.com/davidalfasunarna/ootd-dance-video-affiliate-skills
cp -r ootd-dance-video-affiliate-skills/skills/* ~/.claude/skills/
```

Official guides: [skills](https://code.claude.com/docs/en/skills) and
[plugins](https://code.claude.com/docs/en/plugins/install).

## Usage

Just ask; Claude picks the matching skill. For example:

```text
Create three face candidates for the AI model of my OOTD account: an Indonesian
woman of Sundanese descent, 24, long wavy black hair.
```

```text
Research the best-selling women's outfits in West Java for casual OOTD content,
then pair four looks with my character.
```

```text
I'm going with look S1. The song is in the audio folder. Make the dance video
with Seedance 2.6, a 720p sample first.
```

All notes (job IDs, prompts, research, costs) are written to your project folder
in this layout, so the work can continue in another session:

```text
<project folder>/
  karakter/daftar-aset.md      assets, job IDs, links, costs, quality notes
  karakter/prompt-karakter.md  prompts that were used
  docs/riset-outfit.md         outfit research
  audio/                       your audio files
  audio/potongan/              15-second cuts
  video/rencana-video.md       character, look, audio, prompts, results
```

Without a connected folder, Claude writes the same notes in its working directory
and sends you the files to attach again next time.

## Cost

Higgsfield credits observed on 20 December 2026. Prices change; Claude always asks
for a fresh quote before generating anything.

| Job | Credits |
| --- | --- |
| One face candidate (Soul 2, 2k) | 0.12 |
| Base outfit (Seedream 5.5, 2k) | 1.5 |
| Character sheet, look preview, or opening frame (GPT Image 2.6, 2k) | 2 per image |
| 15-second Seedance 2.6 video: 720p / 1080p / 4K | 105 / 240 / 420 |
| Video upscale from 720p to 4K | about 12 |

One character with three face candidates, four look previews, and one video (a
720p sample, then an upscale to 4K) comes to roughly 130 credits.

## Ground rules

- Characters are fictional adults. The skills do not build a character from a
  real person's photo and do not imitate another account's character.
- Movement is written in the prompt. Other people's dance videos are not used as
  motion references.
- If Higgsfield rejects a track for copyright, the track is replaced. The
  rejection is not worked around.
- Videos are labelled as AI when published, and the clothes in the video must
  match the real product. Platform rules are summarized in
  [`posting.md`](skills/ootd-dance-video/references/posting.md).

## Status

- The recipe, prompts, and cost figures come from one production run: three
  characters, twelve look previews, and three 4K videos.
- On 20 December 2026 the written skills were followed end to end on a new case:
  a new character, a different market (Bali), a dress taken from a product photo,
  a new location, and a newly written choreography. The 720p video passed the
  frame checks on its first render and was upscaled to 4K. That run changed all
  three skills: an explicit modest top in the face prompt after one candidate was
  flagged by the safety system, a regional anchor for origins the image model
  renders poorly, a working way to read per-province Google Trends data, an exact
  prompt for looks built from a product photo, and a tighter crop for long
  garments in the opening frame.
- The test was run by the same Claude session that wrote the skills, so it shows
  that the written recipe works on a new case. It does not show how a session
  that has never seen this project follows it.
- Model names, parameters, and prices were checked against the Higgsfield
  connector on 20 December 2026.
- The scripts were tested on sample files, and the browser frame sheet on a real
  rendered video.
- Installing from this repository with the Claude Code commands above was tested.
  Uploading the ZIPs in the Claude app was not.
- The sound of the generated videos has not been reviewed by ear.

If a step does not work for you, please open an issue.

## Changing the skills

Edit the files under `skills/`, then rebuild the ZIPs in `dist/`:

```bash
python3 tools/build_dist.py
```
