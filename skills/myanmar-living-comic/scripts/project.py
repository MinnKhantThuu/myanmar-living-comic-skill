#!/usr/bin/env python3
"""Private book records, EPUB extraction, exact coverage, WAV timing and export checks."""
import argparse
import array
import hashlib
import json
import math
import posixpath
import re
import shutil
import subprocess
import sys
import wave
import zipfile
from pathlib import Path
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET


class WorkflowError(ValueError):
    pass


def require(condition, message):
    if not condition:
        raise WorkflowError(message)


def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            h.update(block)
    return h.hexdigest()


def save(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + '.tmp')
    temp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    temp.replace(path)


def load(project):
    root = Path(project).expanduser().resolve()
    return root, json.loads((root / 'production.json').read_text(encoding='utf-8'))


def inside(root, relative):
    require(isinstance(relative, str) and bool(relative), 'Missing project-relative file path')
    path = (root / relative).resolve()
    require(path.is_relative_to(root.resolve()), 'File path leaves project: ' + relative)
    return path


def unique(items, label):
    ids = [x['id'] for x in items]
    require(all(isinstance(x, str) and re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_-]{0,127}', x) for x in ids), 'Unsafe ' + label + ' ID')
    require(len(ids) == len(set(ids)), 'Duplicate ' + label + ' ID')
    return {x['id']: x for x in items}


def archive_path(base, href):
    parsed = urlsplit(href)
    require(not parsed.scheme and not parsed.netloc, 'External spine resource is unsupported')
    path = posixpath.normpath(posixpath.join(base, unquote(parsed.path)))
    require(not path.startswith(('../', '/')) and path != '..', 'Unsafe EPUB resource path')
    return path


def extract_epub(path):
    paragraphs, chapters, warnings = [], [], []
    with zipfile.ZipFile(path) as z:
        entries = z.infolist()
        require(len(entries) < 20000 and sum(x.file_size for x in entries) < 256 * 1024**2,
                'EPUB exceeds extraction limits (20,000 entries / 256 MiB expanded)')
        require(len({x.filename for x in entries}) == len(entries), 'Duplicate ZIP entry names')
        container = ET.fromstring(z.read('META-INF/container.xml'))
        rootfile = container.find('.//{*}rootfile')
        require(rootfile is not None, 'No EPUB package root')
        opf_path = archive_path('', rootfile.attrib['full-path'])
        opf = ET.fromstring(z.read(opf_path))
        base = posixpath.dirname(opf_path)
        manifest = {x.attrib['id']: x.attrib for x in opf.findall('./{*}manifest/{*}item')}
        title = opf.findtext('./{*}metadata/{*}title') or Path(path).stem
        author = opf.findtext('./{*}metadata/{*}creator') or 'Unknown author'
        for number, ref in enumerate(opf.findall('./{*}spine/{*}itemref'), 1):
            item = manifest[ref.attrib['idref']]
            href = archive_path(base, item['href'])
            chapter_id = f'C{number:04d}'
            chapter = {'id': chapter_id, 'href': href, 'linear': ref.get('linear', 'yes'), 'paragraphIds': []}
            chapters.append(chapter)
            if item.get('media-type') != 'application/xhtml+xml':
                warnings.append({'chapterId': chapter_id, 'reason': 'Non-XHTML spine item needs manual transcription'})
                continue
            tree = ET.fromstring(z.read(href))
            body = tree.find('.//{*}body')
            require(body is not None, 'No XHTML body: ' + href)
            block_tags = {'p', 'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'li', 'blockquote', 'figcaption', 'pre', 'td', 'th', 'div'}
            def local(node):
                return node.tag.rsplit('}', 1)[-1]
            def text(node):
                parts = []
                if node.text:
                    parts.append(node.text)
                for child in node:
                    if local(child) not in {'script', 'style'}:
                        parts.append('\n' if local(child) == 'br' else text(child))
                    if child.tail:
                        parts.append(child.tail)
                return ''.join(parts)
            def add(value, kind):
                value = re.sub(r'\s+', ' ', value).strip()
                if not value:
                    return
                pid = f'P{len(paragraphs)+1:06d}'
                paragraphs.append({'id': pid, 'chapterId': chapter_id, 'href': href, 'kind': kind, 'text': value})
                chapter['paragraphIds'].append(pid)
            def walk(node):
                tag = local(node)
                if tag in {'script', 'style', 'nav'}:
                    # Navigation is tracked for editorial review, never silently treated as story.
                    if tag == 'nav' and text(node).strip():
                        warnings.append({'chapterId': chapter_id, 'reason': 'Navigation text excluded; inspect source'})
                    return
                if tag in block_tags and not any(local(x) in block_tags for x in list(node.iter())[1:]):
                    add(text(node), tag)
                    return
                add(node.text or '', 'loose-text')
                for child in node:
                    walk(child)
                    add(child.tail or '', 'loose-text')
            walk(body)
            if not chapter['paragraphIds']:
                warnings.append({'chapterId': chapter_id, 'reason': 'No extracted text; inspect image/SVG content'})
            elif any(local(x) in {'img', 'svg'} for x in body.iter()):
                warnings.append({'chapterId': chapter_id, 'reason': 'Images/SVG present; inspect for text and story content'})
    require(paragraphs, 'No text extracted; this EPUB needs transcription or a different source')
    return {'title': title, 'author': author, 'chapters': chapters, 'paragraphs': paragraphs,
            'extractionWarnings': warnings, 'whitespacePolicy': 'Collapse XML whitespace; no Unicode normalization or OCR correction'}


def initialize(epub, output, book_id):
    require(re.fullmatch(r'[a-z0-9][a-z0-9-]{0,63}', book_id), 'Use a lowercase book ID with letters, digits and hyphens')
    source = Path(epub).expanduser().resolve()
    data = extract_epub(source)
    root = Path(output).expanduser().resolve()
    require(not root.exists(), 'Output already exists; use status/resume, not init')
    root.mkdir(parents=True)
    for folder in ['source', 'media/characters', 'media/audio', 'media/pages', 'media/panels', 'exports', 'reports']:
        (root / folder).mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, root / 'source/book.epub')
    save(root / 'source/paragraphs.json', data)
    book = {'schemaVersion': 1, 'revision': 1, 'book': {'id': book_id, 'title': data['title'], 'author': data['author'],
            'sourcePath': 'source/book.epub', 'sourceSha256': sha(source),
            'paragraphsSha256': sha(root / 'source/paragraphs.json'), 'scope': 'full-book',
            'selectedParagraphIds': [x['id'] for x in data['paragraphs']], 'rights': 'not_recorded'},
            'analysis': {'wholeBookRead': False, 'extractionWarningsReviewed': not bool(data['extractionWarnings'])},
            'settings': {'fps': 24, 'pauseFrames': 4, 'styleProfile': 'realistic-color',
                         'font': {'family': None, 'file': None}, 'tts': {}},
            'characters': [], 'lines': [], 'pages': [], 'panels': [], 'events': [], 'backgroundCues': [],
            'timelines': {}, 'exports': {}, 'reviews': {}, 'currentStage': 'source',
            'nextStep': 'Read the whole source and extraction warnings, then build this book cast and full script'}
    save(root / 'production.json', book)
    (root / '.gitignore').write_text('*\n!.gitignore\n', encoding='utf-8')
    return {'project': str(root), 'paragraphs': len(data['paragraphs']), 'chapters': len(data['chapters']),
            'warnings': data['extractionWarnings'], 'next': book['nextStep']}


def check_script(root, data, chapter=None):
    require(sha(root / 'source/paragraphs.json') == data['book']['paragraphsSha256'], 'Extracted source ledger checksum changed')
    source = json.loads((root / 'source/paragraphs.json').read_text(encoding='utf-8'))
    require(sha(inside(root, data['book']['sourcePath'])) == data['book']['sourceSha256'], 'Source EPUB checksum changed')
    require(data['analysis']['wholeBookRead'] is True, 'Whole-book reading is not recorded')
    require(data['analysis']['extractionWarningsReviewed'] is True, 'Extraction warnings need review')
    paragraphs = unique(source['paragraphs'], 'paragraph')
    require(data['book']['selectedParagraphIds'], 'No selected paragraphs')
    selected = data['book']['selectedParagraphIds']
    require(len(set(selected)) == len(selected), 'Duplicate selected paragraph')
    require(all(x in paragraphs for x in selected), 'Unknown selected paragraph')
    if data['book']['scope'] == 'full-book':
        excluded = set(paragraphs) - set(selected)
        require(not excluded, 'Full-book scope has excluded source paragraphs; record a different scope explicitly')
    if chapter:
        require(any(x['id'] == chapter for x in source['chapters']), 'Unknown chapter')
        selected = [x for x in selected if paragraphs[x]['chapterId'] == chapter]
    require(selected, 'No selected text in this chapter')
    characters = unique(data['characters'], 'character')
    narrators = [x for x in characters.values() if x.get('isNarrator')]
    require(len(narrators) == 1, 'Exactly one narrator identity is required')
    require(all(x.get('bookId') == data['book']['id'] for x in characters.values()), 'Character belongs to another book')
    unique(data['lines'], 'line')
    spans = {x: [] for x in selected}
    selected_set = set(selected)
    relevant = []
    for line in data['lines']:
        require(line.get('spans'), 'No source spans for ' + line['id'])
        if chapter and not any(x['paragraphId'] in selected_set for x in line['spans']):
            continue
        require(line['speakerId'] in characters, 'Unknown speaker: ' + line['id'])
        require(line['kind'] in {'narration', 'speech', 'thought', 'attribution', 'sfx'}, 'Unknown line kind: ' + line['id'])
        if line['kind'] in {'narration', 'attribution'}:
            require(line['speakerId'] == narrators[0]['id'], 'Narrator identity changed: ' + line['id'])
        text = ''
        for span in line['spans']:
            pid, start, end = span['paragraphId'], span['start'], span['end']
            require(pid in selected_set, 'Line includes text outside selected scope: ' + line['id'])
            require(isinstance(start, int) and isinstance(end, int) and 0 <= start < end <= len(paragraphs[pid]['text']), 'Invalid source span: ' + line['id'])
            text += paragraphs[pid]['text'][start:end]
            spans[pid].append((start, end))
        require(line['text'] == text, 'Source text differs from spans: ' + line['id'])
        expected = text
        for change in line.get('textChanges', []):
            require(change.get('reviewed') is True and change.get('evidence') and change.get('before') in expected,
                    'Unreviewed or invalid display correction: ' + line['id'])
            expected = expected.replace(change['before'], change['after'], 1)
        require(line['displayText'] == expected.strip(), 'Printed text omission/change: ' + line['id'])
        expected_spoken = line['displayText']
        for change in line.get('pronunciationChanges', []):
            require(change.get('reviewed') is True and change.get('before') in expected_spoken,
                    'Unreviewed pronunciation change: ' + line['id'])
            expected_spoken = expected_spoken.replace(change['before'], change['after'], 1)
        require(line['spokenText'] == expected_spoken, 'Speech differs without a pronunciation record: ' + line['id'])
        relevant.append(line)
    for pid, pieces in spans.items():
        cursor = 0
        for start, end in sorted(pieces):
            require(start == cursor, 'Missing/duplicated source span in ' + pid + ' at offset ' + str(cursor))
            cursor = end
        require(cursor == len(paragraphs[pid]['text']), 'Incomplete paragraph: ' + pid)
    order = {pid: n for n, pid in enumerate(paragraphs)}
    sequence = [(order[s['paragraphId']], s['start']) for line in relevant for s in line['spans']]
    require(sequence == sorted(sequence), 'Performance order differs from source order')
    return relevant


def wav_info(path):
    with wave.open(str(path), 'rb') as w:
        require(w.getnframes() > 0 and w.getsampwidth() == 2 and w.getnchannels() == 1,
                'Use nonempty PCM16 mono WAV: ' + str(path))
        samples = array.array('h', w.readframes(w.getnframes()))
        require(len(samples) == w.getnframes(), 'Truncated PCM samples: ' + str(path))
        if sys.byteorder != 'little':
            samples.byteswap()
        peak = max(abs(x) for x in samples)
        return {'samples': w.getnframes(), 'sampleRate': w.getframerate(),
                'durationSeconds': w.getnframes() / w.getframerate(),
                'clippedSamples': sum(abs(x) >= 32767 for x in samples), 'nonzero': peak > 0,
                'sha256': sha(path)}


def audio_signature(root, data, line):
    char = next(x for x in data['characters'] if x['id'] == line['speakerId'])
    voice = dict(char.get('voice', {}))
    if line['kind'] != 'sfx':
        require(voice.get('referenceWav') and voice.get('permission') and voice.get('provenance'), 'Missing permitted voice reference: ' + line['speakerId'])
        voice['actualReferenceSha256'] = sha(inside(root, voice['referenceWav']))
        require(voice['actualReferenceSha256'] == voice.get('referenceSha256'), 'Voice reference checksum differs: ' + line['speakerId'])
        if voice.get('referenceMode') == 'icl':
            voice['actualTranscriptSha256'] = sha(inside(root, voice['transcriptFile']))
            require(voice['actualTranscriptSha256'] == voice.get('transcriptSha256'), 'Voice transcript checksum differs')
    payload = {'spokenText': line['spokenText'], 'speakerId': line['speakerId'], 'voice': voice,
               'tts': data['settings'].get('tts', {}) if line['kind'] != 'sfx' else {}}
    return hashlib.sha256(json.dumps(payload, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def attach_audio(root, data, line_id, wav):
    check_script(root, data)
    line = next((x for x in data['lines'] if x['id'] == line_id), None)
    require(line is not None, 'Unknown line')
    info = wav_info(Path(wav))
    require(info['nonzero'] and info['clippedSamples'] == 0, 'Silent or clipped audio needs repair')
    require(re.fullmatch(r'[A-Za-z0-9_-]+', line_id), 'Unsafe line ID')
    rel = 'media/audio/' + line_id + '-' + info['sha256'][:12] + '.wav'
    dest = inside(root, rel)
    if dest.exists():
        require(sha(dest) == info['sha256'], 'Audio filename collision')
    else:
        shutil.copy2(wav, dest)
    line['audio'] = dict(path=rel, inputSha256=audio_signature(root, data, line), **info)
    save(root / 'production.json', data)
    return {'lineId': line_id, **line['audio']}


def make_plan(root, data):
    lines = check_script(root, data)
    require(lines, 'No performance lines')
    panels = unique(data['panels'], 'panel')
    fps, gap = data['settings']['fps'], data['settings']['pauseFrames']
    require(isinstance(fps, int) and 1 <= fps <= 60 and isinstance(gap, int) and gap >= 0, 'Invalid fps/pauseFrames')
    cursor, clips, visuals, seen = 0, [], [], set()
    for line in lines:
        pid = line.get('panelId')
        require(pid in panels, 'Missing action panel for ' + line['id'])
        info = line.get('audio', {})
        audio = wav_info(inside(root, info.get('path')))
        require(info.get('sha256') == audio['sha256'] and info.get('inputSha256') == audio_signature(root, data, line), 'Stale audio: ' + line['id'])
        require(audio['nonzero'] and audio['clippedSamples'] == 0, 'Silent/clipped audio: ' + line['id'])
        if not visuals or visuals[-1]['panelId'] != pid:
            require(pid not in seen, 'Panel appears in noncontiguous line groups: ' + pid)
            seen.add(pid)
            visuals.append({'panelId': pid, 'fromFrame': cursor, 'durationInFrames': 0})
        duration = math.ceil(audio['durationSeconds'] * fps)
        clips.append({'lineId': line['id'], 'speakerId': line['speakerId'], 'kind': line['kind'],
                      'audioPath': info['path'], 'fromFrame': cursor, 'durationInFrames': duration})
        pause = line.get('pauseFrames', gap)
        require(isinstance(pause, int) and pause >= 0, 'Invalid line pause: ' + line['id'])
        cursor += duration + pause
        visuals[-1]['durationInFrames'] = cursor - visuals[-1]['fromFrame']
    plan = {'fps': fps, 'durationInFrames': cursor, 'audio': clips, 'visuals': visuals,
            'productionSha256': sha(root / 'production.json'), 'note': 'Editorial plan; inspect actual ChatCut timing and pixels before export'}
    save(root / 'timeline-plan.json', plan)
    return {'lines': len(clips), 'panels': len(visuals), 'frames': cursor, 'seconds': cursor / fps}


def check_exports(root, data):
    require(shutil.which('ffprobe'), 'ffprobe is required')
    check_script(root, data)
    plan = json.loads((root / 'timeline-plan.json').read_text(encoding='utf-8'))
    require(plan['productionSha256'] == sha(root / 'production.json'), 'Timeline plan is stale; rerun plan after production changes')
    # Recheck media instead of trusting an old timeline plan's references.
    for line in data['lines']:
        info = line.get('audio', {})
        require(sha(inside(root, info.get('path'))) == info.get('sha256'), 'Audio changed after plan: ' + line['id'])
        require(info.get('inputSha256') == audio_signature(root, data, line), 'Stale audio inputs: ' + line['id'])
    reports = {}
    for platform, width, height in [('youtube', 1920, 1080), ('tiktok', 1080, 1920)]:
        entry = data['exports'].get(platform)
        require(entry and entry.get('path') and entry.get('renderId'), 'Missing finished export record: ' + platform)
        path = inside(root, entry['path'])
        probe = json.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-show_streams', '-of', 'json', str(path)], text=True))
        video = next((x for x in probe['streams'] if x['codec_type'] == 'video'), None)
        audio = next((x for x in probe['streams'] if x['codec_type'] == 'audio'), None)
        require(video and audio, 'Missing video or audio stream: ' + platform)
        require((video['width'], video['height']) == (width, height), 'Wrong canvas: ' + platform)
        numerator, denominator = map(int, video['avg_frame_rate'].split('/'))
        require(denominator and abs(numerator / denominator - plan['fps']) < .001, 'Wrong fps: ' + platform)
        require(video['codec_name'] == 'h264' and audio['codec_name'] == 'aac', 'Expected H.264/AAC: ' + platform)
        require(int(video.get('nb_frames', 0)) == plan['durationInFrames'], 'Frame count differs from plan: ' + platform)
        require(abs(float(audio.get('duration', 0)) - plan['durationInFrames'] / plan['fps']) < .25, 'Audio duration differs from plan: ' + platform)
        reports[platform] = {'path': entry['path'], 'bytes': path.stat().st_size, 'sha256': sha(path),
                             'renderId': entry['renderId'], 'width': width, 'height': height,
                             'fps': plan['fps'], 'frames': int(video['nb_frames'])}
    result = {'exports': reports, 'productionSha256': sha(root / 'production.json'),
              'technicalFileChecks': 'passed', 'visualInspection': 'not established by this command',
              'pronunciationAndMixAcceptance': 'not established by this command'}
    save(root / 'reports/export-integrity.json', result)
    return result


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest='command', required=True)
    init = subs.add_parser('init', help='Extract an EPUB into a new private project')
    init.add_argument('--epub', required=True); init.add_argument('--output', required=True); init.add_argument('--book-id', required=True)
    for name in ['status', 'check-script', 'attach-audio', 'plan', 'check-exports']:
        command = subs.add_parser(name); command.add_argument('--project', required=True)
        if name == 'check-script': command.add_argument('--chapter')
        if name == 'attach-audio': command.add_argument('--line', required=True); command.add_argument('--wav', required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == 'init': result = initialize(args.epub, args.output, args.book_id)
        else:
            root, data = load(args.project)
            if args.command == 'status': result = {'book': data['book']['title'], 'scope': data['book']['scope'], 'stage': data['currentStage'], 'nextStep': data['nextStep'], 'reviews': data['reviews']}
            elif args.command == 'check-script': result = {'completeLines': len(check_script(root, data, args.chapter)), 'chapter': args.chapter, 'scope': data['book']['scope']}
            elif args.command == 'attach-audio': result = attach_audio(root, data, args.line, args.wav)
            elif args.command == 'plan': result = make_plan(root, data)
            elif args.command == 'check-exports': result = check_exports(root, data)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (ValueError, OSError, KeyError, StopIteration, TypeError, ET.ParseError, zipfile.BadZipFile, wave.Error, subprocess.CalledProcessError) as error:
        print(json.dumps({'error': str(error)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
