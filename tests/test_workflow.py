import copy
import importlib.util
import json
import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import unittest
import wave
import zipfile
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parents[1] / 'skills/myanmar-living-comic/scripts'
sys.path.insert(0, str(SCRIPTS))
import project
import howard
from make_demo import write_demo


def wav(path, seconds=.11, rate=24000):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    count = int(seconds * rate)
    values = [int(2500 * math.sin(2 * math.pi * 330 * n / rate)) for n in range(count)]
    with wave.open(str(path), 'wb') as f:
        f.setparams((1, 2, rate, count, 'NONE', 'not compressed'))
        f.writeframes(struct.pack('<' + 'h' * count, *values))
    return path


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.epub = write_demo(self.base / 'demo.epub')
        project.initialize(self.epub, self.base / 'production', 'demo-book')
        self.root, self.data = project.load(self.base / 'production')
        self.source = json.loads((self.root / 'source/paragraphs.json').read_text())
        self.data['analysis'] = {'wholeBookRead': True, 'extractionWarningsReviewed': True}
        reference = wav(self.root / 'media/characters/narrator.wav')
        self.data['characters'] = [{'id': 'narrator', 'bookId': 'demo-book', 'isNarrator': True,
            'voice': {'referenceWav': 'media/characters/narrator.wav', 'referenceSha256': project.sha(reference),
                      'provenance': 'synthetic test tone, not a human voice', 'permission': 'test fixture'}}]
        for number, para in enumerate(self.source['paragraphs'], 1):
            self.data['lines'].append({'id': f'L{number:06d}', 'spans': [{'paragraphId': para['id'], 'start': 0, 'end': len(para['text'])}],
                                      'text': para['text'], 'displayText': para['text'], 'spokenText': para['text'],
                                      'speakerId': 'narrator', 'kind': 'narration', 'panelId': f'panel-{number}'})
            self.data['panels'].append({'id': f'panel-{number}'})
        self.flush()

    def flush(self):
        project.save(self.root / 'production.json', self.data)

    def audio(self):
        for line in self.data['lines']:
            take = wav(self.base / (line['id'] + '.wav'))
            project.attach_audio(self.root, self.data, line['id'], take)

    def test_init_source_and_refuse_overwrite(self):
        self.assertEqual(len(self.source['paragraphs']), 3)
        self.assertEqual(self.source['chapters'][0]['href'], 'EPUB/story.xhtml')
        self.assertEqual(self.data['book']['sourceSha256'], project.sha(self.epub))
        with self.assertRaisesRegex(project.WorkflowError, 'already exists'):
            project.initialize(self.epub, self.root, 'demo-book')

    def test_full_script_and_chapter(self):
        self.assertEqual(len(project.check_script(self.root, self.data)), 3)
        self.assertEqual(len(project.check_script(self.root, self.data, 'C0001')), 3)

    def test_missing_and_duplicate_source_rejected(self):
        missing = copy.deepcopy(self.data);missing['lines'].pop()
        with self.assertRaisesRegex(project.WorkflowError, 'Incomplete'):
            project.check_script(self.root, missing)
        duplicate = copy.deepcopy(self.data);duplicate['lines'].append(dict(duplicate['lines'][0], id='duplicate'))
        with self.assertRaisesRegex(project.WorkflowError, 'duplicated'):
            project.check_script(self.root, duplicate)

    def test_reordered_source_and_scope_rejected(self):
        swapped = copy.deepcopy(self.data);swapped['lines'].reverse()
        with self.assertRaisesRegex(project.WorkflowError, 'order'):
            project.check_script(self.root, swapped)
        self.data['book']['selectedParagraphIds'].pop()
        with self.assertRaisesRegex(project.WorkflowError, 'excluded'):
            project.check_script(self.root, self.data)

    def test_narrator_and_book_identity_rejected(self):
        self.data['characters'].append({'id': 'other', 'bookId': 'demo-book', 'isNarrator': True})
        with self.assertRaisesRegex(project.WorkflowError, 'Exactly one'):
            project.check_script(self.root, self.data)
        self.data['characters'].pop();self.data['characters'][0]['bookId'] = 'another-book'
        with self.assertRaisesRegex(project.WorkflowError, 'another book'):
            project.check_script(self.root, self.data)

    def test_text_changes_need_review_and_exact_transform(self):
        line = self.data['lines'][0];original = line['displayText']
        line['displayText'] = original.replace('မိုးစက်', 'မိုးမိုး', 1)
        line['spokenText'] = line['displayText']
        with self.assertRaisesRegex(project.WorkflowError, 'Printed text'):
            project.check_script(self.root, self.data)
        line['textChanges'] = [{'before': 'မိုးစက်', 'after': 'မိုးမိုး', 'reviewed': True, 'evidence': 'deliberate editorial test fixture'}]
        self.assertEqual(len(project.check_script(self.root, self.data)), 3)
        line['spokenText'] = line['displayText'] + ' omitted source replacement'
        with self.assertRaisesRegex(project.WorkflowError, 'Speech differs'):
            project.check_script(self.root, self.data)

    def test_unsafe_id_and_path_rejected(self):
        self.data['lines'][0]['id'] = '../../unsafe'
        with self.assertRaisesRegex(project.WorkflowError, 'Unsafe'):
            project.check_script(self.root, self.data)
        with self.assertRaisesRegex(project.WorkflowError, 'leaves project'):
            project.inside(self.root, '../outside')
        with self.assertRaisesRegex(project.WorkflowError, 'Unsafe EPUB'):
            project.archive_path('EPUB', '../../outside.xhtml')

    def test_source_mutation_rejected(self):
        with (self.root / 'source/book.epub').open('ab') as f:f.write(b'changed')
        with self.assertRaisesRegex(project.WorkflowError, 'checksum'):
            project.check_script(self.root, self.data)

    def test_extracted_ledger_mutation_rejected(self):
        file = self.root / 'source/paragraphs.json'
        value = json.loads(file.read_text());value['paragraphs'][0]['text'] = 'altered extracted source'
        project.save(file, value)
        with self.assertRaisesRegex(project.WorkflowError, 'ledger checksum'):
            project.check_script(self.root, self.data)

    def test_silent_audio_rejected(self):
        p=self.base/'silent.wav'
        with wave.open(str(p),'wb') as f:
            f.setparams((1,2,24000,2400,'NONE','none'));f.writeframes(b'\0'*4800)
        with self.assertRaisesRegex(project.WorkflowError, 'Silent'):
            project.attach_audio(self.root,self.data,'L000001',p)

    def test_measured_plan_and_stale_inputs(self):
        self.audio();plan = project.make_plan(self.root, self.data)
        self.assertEqual(plan['frames'], 3 * (3 + 4))
        saved = json.loads((self.root/'timeline-plan.json').read_text())
        self.assertEqual(saved['audio'][1]['fromFrame'], 7)
        self.data['settings']['tts']['seed'] = 43
        with self.assertRaisesRegex(project.WorkflowError, 'Stale audio'):
            project.make_plan(self.root,self.data)

    def test_changed_reference_rejected(self):
        self.audio()
        wav(self.root/'media/characters/narrator.wav',seconds=.2)
        with self.assertRaisesRegex(project.WorkflowError, 'reference checksum'):
            project.make_plan(self.root,self.data)

    def test_noncontiguous_panel_rejected(self):
        self.audio();self.data['lines'][-1]['panelId']='panel-1'
        with self.assertRaisesRegex(project.WorkflowError,'noncontiguous'):
            project.make_plan(self.root,self.data)

    @unittest.skipUnless(os.name != 'nt', 'POSIX executable fixture')
    def test_howard_adapter_reuse_and_invalidation(self):
        runtime = self.base/'fake-howard.py'
        runtime.write_text('#!'+sys.executable+'\nimport sys,wave,struct\nif "--help" in sys.argv:\n print("--ref-wav --ref-text --model");sys.exit(1)\nsys.stdin.read()\np=sys.argv[sys.argv.index("-o")+1]\nwith wave.open(p,"wb") as w:\n w.setparams((1,2,24000,2400,"NONE","none"));w.writeframes(struct.pack("<h",1000)*2400)\n')
        runtime.chmod(0o755)
        model=self.base/'model.gguf';codec=self.base/'codec.gguf';model.write_bytes(b'fake model');codec.write_bytes(b'fake codec')
        self.data['settings']['tts']={'runtimePath':str(runtime),'modelPath':str(model),'codecPath':str(codec)};self.flush()
        first=howard.synthesize(self.root,'L000001');self.assertEqual(first[0]['status'],'generated')
        second=howard.synthesize(self.root,'L000001');self.assertIn('reused',second[0]['status'])
        root,data=project.load(self.root);data['settings']['tts']['seed']=99;project.save(root/'production.json',data)
        third=howard.synthesize(self.root,'L000001');self.assertEqual(third[0]['status'],'generated')

    @unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg integration tools unavailable')
    def test_actual_synthetic_exports_and_wrong_canvas(self):
        self.audio()
        for platform in ['youtube','tiktok']:
            self.data['exports'][platform]={'path':'exports/'+platform+'.mp4','renderId':'synthetic-fixture-'+platform}
        self.flush();plan=project.make_plan(self.root,self.data)
        for platform,size in [('youtube','1920x1080'),('tiktok','1080x1920')]:
            subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','color=c=blue:s='+size+':r=24',
                            '-f','lavfi','-i','anullsrc=r=48000:cl=stereo','-t',str(plan['frames']/24),
                            '-c:v','libx264','-preset','ultrafast','-pix_fmt','yuv420p','-c:a','aac',
                            str(self.root/self.data['exports'][platform]['path'])],check=True)
        report=project.check_exports(self.root,self.data)
        self.assertEqual(report['technicalFileChecks'],'passed')
        self.assertIn('not established',report['visualInspection'])
        self.data['exports']['youtube']['path']='exports/tiktok.mp4';self.flush();project.make_plan(self.root,self.data)
        with self.assertRaisesRegex(project.WorkflowError,'Wrong canvas'):
            project.check_exports(self.root,self.data)


if __name__ == '__main__':
    unittest.main()
