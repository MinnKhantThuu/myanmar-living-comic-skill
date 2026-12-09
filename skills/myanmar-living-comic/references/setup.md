# Setup on another computer

## Capabilities to establish first

| Capability | Required for | How to check |
| --- | --- | --- |
| A file-capable coding/media agent | Reading this skill, literary decisions and orchestration | The agent can read/write the private production directory and invoke local commands |
| Python 3.10+ | Included helpers | `python3 --version`; helpers use the standard library |
| FFmpeg and ffprobe | Read-only media checks and final file inspection | `ffmpeg -version` and `ffprobe -version` |
| Howard model + compatible runtime | Burmese performances | Follow `howard.md` and generate/listen to a short test |
| Image creation/editing tools | Character references and clean comic art | Confirm the agent's actual image tool and account access before generation |
| Myanmar shaping renderer + chosen font | Editable lettering, page/panel output | Render stacked marks and inspect pixels with the exact font |
| ChatCut hosted connector and signed-in editor | Editable timelines, soundtrack placement and exports | Load the host's ChatCut basics/import/verification/export skills and read live tools |
| PDF/page export capability | Finished comic book | Export lettered pages in order and inspect the resulting book |

The included helpers do not supply image generation, a font renderer, a PDF compositor, or a video editor. The agent must execute those stages with its real tools. State any missing capability before a long production run. Do not silently replace Howard, the requested font, the editable editor, or a full book with an abridged sample.

## Install the skill

In Codex, ask its skill installer to install `skills/myanmar-living-comic` from this repository's GitHub URL. For a manual install, copy that folder into your own Codex skills directory, normally `~/.codex/skills/`. Keep the folder name `myanmar-living-comic`. It will be discoverable on the next turn. Other agents that support `SKILL.md` can load the same package; their available media tools and account access may differ.

Do not install the whole repository as the skill folder. The release ZIP contains a top-level `myanmar-living-comic/` package suitable for copying into a skills directory. Installing it does not install models, create accounts or start paid generation.

## Start with private project storage

Choose a writable directory with enough room for original art, audio takes and two video formats. Prefer a fast SSD. Keep book projects outside this public repository. The initializer refuses to overwrite an existing project and creates a local `.gitignore` that ignores its contents.

From the installed skill directory:

```sh
python3 scripts/project.py init --epub '/path/to/book.epub' --output '/path/to/private/book-run' --book-id my-book
python3 scripts/project.py status --project '/path/to/private/book-run'
```

The agent replaces these example paths with paths supplied or discovered on the current computer. Windows users can invoke their Python executable and use their own absolute paths. No home directory, mounted volume, model location or account ID from the original author is required.

## Inputs the user supplies

An accessible EPUB, requested full-book or pilot scope, a font file they can use, permitted voice references and exact reference transcripts, plus access/budget for the media tools. Default to the real U Moe font for this workflow. If another font is explicitly requested, record the change. Do not publish or upload licensed font files merely because the final image uses them.

Confirm the source and voice permissions relevant to the requested use. A private adaptation request does not automatically authorize public posting. Keep credentials in the host's supported secret store, outside manifests and prompts committed to Git.
