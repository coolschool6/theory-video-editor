# Theory Video Editor

A Codex skill for building a video around clues, contradictions and discoveries. It covers scripting, shot timing, voice direction, evidence graphics, music selection and review.

## Use with Codex

Clone the repository into your Codex skills directory. The default location is `~/.codex/skills/theory-video-editor`. If you use a custom Codex home, place the repository under its `skills` directory. Open a new session and try this prompt.

> Use $theory-video-editor to build a short reveal around the phrase “the second staircase.” Show the original quote, let the viewer notice the odd word, then compare the two floor plans.

## Explore the references

- [Skill instructions](SKILL.md)
- [20 suspense edits, 20 sound effects and a timed mystery scene](references/suspense.md)
- [Reveal examples and timing](references/reveals.md)
- [Camera moves, audio and review](references/craft.md)
- [Reference scenes with timestamps](references/scenes.md)
- [Music cue index](references/music.csv)

## Find music by moment

Run the cue finder with Python 3 from the repository root. It uses the standard library.

```sh
python scripts/cues.py --list-edits
python scripts/cues.py --edit suspicious-word
python scripts/cues.py --edit false-ending
python scripts/cues.py --moment discovery
python scripts/cues.py --moment quote
python scripts/cues.py --repeat
python scripts/cues.py --help
```

The index links to listening examples. It contains no recordings and grants no permission to reuse third-party music or footage.
