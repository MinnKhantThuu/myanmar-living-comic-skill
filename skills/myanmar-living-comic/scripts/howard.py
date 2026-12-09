#!/usr/bin/env python3
"""Generate resumable Howard lines through a user-configured qwentts.cpp CLI."""
import argparse
import json
import os
import subprocess
import tempfile
import time
from pathlib import Path
from project import (WorkflowError, require, load, check_script, sha, save, inside,
                     audio_signature, attach_audio)


def synthesize(project, line_id=None, timeout=180):
    root, data = load(project)
    lines = check_script(root, data)
    if line_id:
        lines = [x for x in lines if x['id'] == line_id]
        require(lines, 'Unknown line ID')
    config = data['settings']['tts']
    runtime = Path(config['runtimePath']).expanduser().resolve()
    model = Path(config['modelPath']).expanduser().resolve()
    codec = Path(config['codecPath']).expanduser().resolve()
    require(all(p.is_file() for p in [runtime, model, codec]), 'Configure existing runtime, model and codec files')
    help_result = subprocess.run([str(runtime), '--help'], capture_output=True, text=True, check=False)
    help_text = help_result.stdout + help_result.stderr
    require(help_result.returncode in (0, 1) and '--ref-wav' in help_text and '--model' in help_text, 'This helper needs the documented qwentts.cpp CLI')
    # Store file identity before generating; a changed model invalidates old line signatures.
    config.update(runtimeSha256=sha(runtime), modelSha256=sha(model), codecSha256=sha(codec))
    save(root / 'production.json', data)
    voices = {x['id']: x for x in data['characters']}
    results = []
    for line in lines:
        if line['kind'] == 'sfx':
            results.append({'lineId': line['id'], 'status': 'needs actual story sound, not TTS'})
            continue
        voice = voices[line['speakerId']]['voice']
        require(voice.get('permission') and voice.get('provenance'), 'Record voice permission/provenance: ' + line['speakerId'])
        require(voice.get('referenceMode', 'x-vector') in {'x-vector', 'icl'}, 'Unknown voice reference mode')
        reference = inside(root, voice['referenceWav'])
        require(sha(reference) == voice['referenceSha256'], 'Voice reference changed: ' + line['speakerId'])
        signature = audio_signature(root, data, line)
        previous = line.get('audio', {})
        if previous.get('inputSha256') == signature and previous.get('path'):
            path = inside(root, previous['path'])
            if path.is_file() and sha(path) == previous.get('sha256'):
                results.append({'lineId': line['id'], 'status': 'reused matching complete audio'})
                continue
        with tempfile.TemporaryDirectory(prefix='howard-', dir=root / 'media/audio') as work:
            out = Path(work) / 'take.wav'
            cmd = [str(runtime), '--model', str(model), '--codec', str(codec), '--ref-wav', str(reference),
                   '--format', 'wav16', '--seed', str(config.get('seed', 42)),
                   '--temp', str(config.get('temperature', .65)), '--top-p', str(config.get('topP', .9)),
                   '--sub-temp', str(config.get('subTemperature', .15)),
                   '--max-new', str(config.get('maxNewFrames', 400)), '-o', str(out)]
            if config.get('device'):
                cmd.extend(['--device', config['device']])
            if voice.get('referenceMode', 'x-vector') == 'icl':
                require('--ref-text' in help_text, 'Runtime has no reference-transcript option')
                transcript = inside(root, voice['transcriptFile'])
                require(sha(transcript) == voice['transcriptSha256'], 'Reference transcript changed')
                cmd.extend(['--ref-text', str(transcript)])
            require(line['spokenText'].strip(), 'Empty speech: ' + line['id'])
            started = time.monotonic()
            env = dict(os.environ, QWENTTS_ICL_NONSTREAMING='1')
            log = root / 'reports' / (line['id'] + '-' + Path(work).name + '-howard.log')
            # No shell; speech goes to stdin and remains in the private project.
            with log.open('w', encoding='utf-8') as stream:
                subprocess.run(cmd, input=line['spokenText'] + '\n', text=True, env=env,
                               stdout=stream, stderr=subprocess.STDOUT, check=True, timeout=timeout)
            info = attach_audio(root, data, line['id'], out)
            result = {'lineId': line['id'], 'status': 'generated', 'wallSeconds': round(time.monotonic()-started, 3),
                      'audio': info, 'logPath': str(log.relative_to(root)), 'listeningAcceptance': 'not_checked'}
            save(root / 'reports' / (line['id'] + '-' + signature[:12] + '-' + info['sha256'][:8] + '-generation.json'), result)
            results.append(result)
    return results


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--project', required=True); p.add_argument('--line'); p.add_argument('--timeout', type=int, default=180)
    args = p.parse_args()
    try:
        require(args.timeout > 0, 'Timeout must be positive')
        print(json.dumps(synthesize(args.project, args.line, args.timeout), ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError, subprocess.SubprocessError) as error:
        print(json.dumps({'error': str(error), 'retry': 'No automatic retries. Inspect the private project log and rerun only the affected line.'}), file=__import__('sys').stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
