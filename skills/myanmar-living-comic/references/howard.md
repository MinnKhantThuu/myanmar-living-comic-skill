# Howard setup and generation

## Runtime and model

Use [Howard 0.6B](https://huggingface.co/aungzaythant/Howard-0.6B) with a compatible [qwentts.cpp runtime](https://github.com/ServeurpersoCom/qwentts.cpp). Review their current instructions and licenses before downloading. This package contains neither weights nor upstream runtime code. Keep the runtime revision, model/codec filenames, quantization and actual file hashes in the private project.

The original pilot used qwentts.cpp revision `2edb35f87b709a070b2d5379f77e5c52a1daa585` and Howard Q8_0 talker/codec GGUFs on Apple Metal. That is a reproducibility reference, not a requirement to overwrite an installed runtime. A different revision/backend needs its own short generation check. Follow upstream build instructions for the host, then run the actual binary's `--help`; use its supported flags.

Download Howard's GGUF talker and matching codec from the model repository. Do not accidentally substitute the generic upstream Qwen speech model. Record actual paths after downloading. The model card describes additional runtimes, but the included helper targets the qwentts.cpp CLI only.

In `production.json`, configure `settings.tts`:

```json
{
  "runtimePath": "/your/runtime/build/qwen-tts",
  "modelPath": "/your/models/Howard-0.6B-Q8_0.gguf",
  "codecPath": "/your/models/Howard-12Hz-codec-Q8_0.gguf",
  "device": "MTL0",
  "seed": 42,
  "temperature": 0.65,
  "topP": 0.9,
  "subTemperature": 0.15,
  "maxNewFrames": 400
}
```

Replace all example paths. Omit `device` to let a compatible runtime select its backend, or use the actual supported CPU/GPU name. These sampling values are starting values from a pilot, not pronunciation guarantees. A 400-frame cap is unsuitable for a long monologue: split into complete short sentence units before generation and check that every ending survived.

## Voice preparation

Assign a fixed voice reference per speaking identity. Use permission-backed recordings and retain their exact transcripts. Listen for age, gender and delivery suitability before bulk generation. A first-person male protagonist needs an appropriate male identity; another book may require a different narrator. Keep the narrator's own dialogue and thoughts in that identity. Distinct random seeds do not produce a consistent cast by themselves.

Store references under `media/characters/` and fill each character's `voice` record as described in `records.md`. X-vector mode passes the reference WAV only. ICL mode also requires a transcript file and a runtime supporting `--ref-text`. The helper records file hashes and does not fabricate transcripts. Existing Nara pronunciation phonemes are not Howard inputs.

## Generate, resume and inspect

After the complete selected script passes coverage:

```sh
python3 scripts/project.py check-script --project '/path/to/private/book-run'
python3 scripts/howard.py --project '/path/to/private/book-run' --line L000001
```

Listen to that actual output before scaling the same voice through the book. With a suitable reference and approved scope, omit `--line` to generate remaining speech units. Matching complete outputs are reused by input/audio hashes. Changed text, voice or model settings trigger fresh takes while retaining older content-addressed audio.

The helper runs locally without a shell, writes per-line private logs, stops on the first failure, and uses a bounded timeout with no automatic retry loop. Inspect the exact failed line and its log before retrying. A success exit or an output WAV does not establish complete or natural speech. Measure duration, listen for missing/repeated syllables and clipped endings, and split a troublesome long unit at real sentence boundaries. Preserve the original take and update source spans when splitting.

Human or properly supported listening review is separate from waveform checks. Record the method used; do not describe an automatic transcript as a listening review. Keep display text unchanged when recording a reviewed speech-only pronunciation spelling.

## Story effects

`kind: sfx` is deliberately not synthesized by the helper. Acquire or record the actual permitted action sound and keep its provenance. Attach its complete WAV to the corresponding line:

```sh
python3 scripts/project.py attach-audio --project '/path/to/private/book-run' --line L000013 --wav '/path/to/actual-effect.wav'
```

Use the same command for an externally prepared Howard take after recording its generation settings. The helper expects PCM16 mono WAV and rejects empty/silent/clipped files. It does not normalize or trim audio, and a clean technical file can still have poor pronunciation or the wrong dramatic sound.
