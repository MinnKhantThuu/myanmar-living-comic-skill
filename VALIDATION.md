# v0.1.0 validation

Checked on 9 December 2026. The local host was macOS on Apple silicon. This release packages a reusable agent workflow and local helpers; its checks are narrower than accepting an entire adapted novel.

## Checks run locally

- Fifteen Python regression tests passed, including a real FFmpeg/ffprobe integration check on both output dimensions. The video fixtures contain synthetic pictures and audio, not a finished comic.
- Source tests cover original EPUB extraction, source/ledger checksum changes, missing/duplicated/reordered spans, full-book exclusions, narrator/book identity, declared text changes and safe paths.
- Audio tests cover silent files, measured frame timing, changed voice references, stale model/settings fingerprints and noncontiguous panel groups.
- A controlled fake runtime exercises actual subprocess invocation, matching-output reuse and regeneration after a settings change. It also covers the qwentts.cpp convention of returning exit code 1 for valid help text.
- The Howard helper was run against a real local qwentts.cpp binary at revision `2edb35f87b709a070b2d5379f77e5c52a1daa585`, with Howard Q8_0 model/codec on Metal. An original Burmese fixture sentence produced 4.4 seconds of nonzero PCM16 mono 24 kHz audio with no clipped samples. A second invocation reused that complete matching take.
- Skill frontmatter was checked with the Codex skill-creator validator. Local Markdown links, package contents and the source-only release archive were inspected before publication.

The real Howard check used a previously available private synthetic voice reference. Neither that reference nor generated audio is included in this repository or release. A successful runtime check does not establish natural pronunciation, acting quality or permission to reuse that reference elsewhere.

## Remaining production checks

This public package has not completed a whole novel, a public-source image-generation run, cross-platform Burmese font rendering, or a new ChatCut full-book export. Its workflow was derived from a manually produced short pilot with those production stages, but the private pilot's media and project are not bundled as a public demonstration.

Other operating systems, runtime revisions, GPUs and agent media connectors need their own preflight. Source correctness, character continuity, lettering, speech, mix and actual exported pixels/sound must be reviewed for each book. Human acceptance is always recorded separately from helper success.

GitHub checks rerun the helper tests and source-only packaging. They do not call paid media providers, download models or claim a creative production review. The FFmpeg integration test is explicitly skipped on a runner without those binaries.
