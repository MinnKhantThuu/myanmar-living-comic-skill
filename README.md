# Myanmar Living Comic

A reusable workflow skill for turning a Burmese EPUB into a complete color comic, consistent Howard performances, an editable ChatCut project, and two finished videos: YouTube 1920×1080 and TikTok 1080×1920.

[မြန်မာလို အသုံးပြုနည်း](README.my.md) · [Full production workflow](skills/myanmar-living-comic/references/workflow.md) · [Setup](skills/myanmar-living-comic/references/setup.md)

## Install and ask

Give a skill-capable agent this request:

> Install the skill at `skills/myanmar-living-comic` from https://github.com/MinnKhantThuu/myanmar-living-comic-skill. Then use `$myanmar-living-comic` to adapt my EPUB through the complete comic and both finished video formats. Start with the setup check and preserve all source wording.

For manual Codex installation, copy `skills/myanmar-living-comic/` into your Codex skills directory, normally `~/.codex/skills/`. The skill is available on the next turn. A release ZIP provides that folder without the rest of the repository.

Use your own EPUB, permitted voice references, exact transcripts and font. The package includes no novels, comic scans, voice recordings, fonts, models, private service IDs or credentials.

## What it does

The agent reads the whole book, establishes a fresh cast and fixed narrator identity, maps complete source spans, creates varied comic pages with editable Burmese lettering, generates Howard speech and real action sounds, adds background sound only where useful, and assembles both editable video formats. A full-book request continues through all agreed chapters; a pilot remains scoped to its selected scene.

The included Python helpers prepare private project records, catch missing/duplicated text, run resumable Howard lines through a configured runtime, measure WAV timing, build a frame plan and check downloaded exports. They retain source hashes, reference identity and per-line provenance. Changed inputs invalidate audio reuse.

This is an agent workflow with local helpers. Image generation, Myanmar font shaping, comic PDF composition and ChatCut editing/export require the executing agent's actual tools and accounts. Installing this skill does not supply those services or make production entirely offline. Missing dependencies are identified during setup, before bulk generation.

## Rehearse without someone else's book

From the installed skill directory, use the original tiny Burmese fixture:

```sh
python3 scripts/make_demo.py '/path/to/private/demo.epub'
python3 scripts/project.py init --epub '/path/to/private/demo.epub' --output '/path/to/private/demo-run' --book-id demo-book
python3 scripts/project.py status --project '/path/to/private/demo-run'
```

Ask the agent to follow the full workflow on this fixture. The helpers do not infer its cast or fabricate art/audio: the agent fills the records, uses real media capabilities and performs the stated checks. The fixture is a technical rehearsal, not a finished showcase novel.

## Production records and checks

Read [the record contract](skills/myanmar-living-comic/references/records.md) for the manifest and [verification/recovery](skills/myanmar-living-comic/references/verification.md) for what each check proves. Keep each book outside this repository. A downloaded MP4 and its checksum are separate evidence from natural pronunciation, good acting or human acceptance.

The workflow was derived from a manually produced short Burmese comic pilot. The shareable package is tested with original synthetic fixtures; a complete novel and every operating system/provider combination have not been validated. Users still need to review each book's actual text, art, speech and mix. [Release validation](VALIDATION.md) states the checked scope.

## Development

Python 3.10+ is sufficient for the core tests. FFmpeg/ffprobe enable the synthetic export integration check.

```sh
python3 -m unittest discover -s tests -v
```

The MIT license covers this repository's original instructions, helpers and demonstration text. External models, runtimes, media, voices and fonts retain their own licenses. The skill does not grant rights to publish a source book. No public upload is part of normal production unless the user requests it.
