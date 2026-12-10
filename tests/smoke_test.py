"""Offline tests; no third-party installation or network access."""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
import warnings
import zipfile

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('validator',ROOT/'scripts/validate-slides.py')
validator=importlib.util.module_from_spec(spec)
spec.loader.exec_module(validator)

class SmokeTests(unittest.TestCase):
    def test_manifest(self):
        manifest=json.loads((ROOT/'dependencies.json').read_text())
        self.assertEqual(len(manifest['skills']),6)
        self.assertIn('name: presentashka',(ROOT/'SKILL.md').read_text())
        self.assertEqual(len(json.loads((ROOT/'library/index.json').read_text())['entries']),12)
    def test_shell_syntax(self):
        for path in (ROOT/'scripts').glob('*.sh'):
            subprocess.run(['bash','-n',str(path)],check=True)
    def test_missing_dependencies_and_setup(self):
        with tempfile.TemporaryDirectory() as d:
            env=dict(os.environ,PRESENTASHKA_SKILLS_DIR=d)
            r=subprocess.run(['bash',str(ROOT/'scripts/check-dependencies.sh')],env=env,capture_output=True,text=True,check=True)
            self.assertIn('OPTIONAL MISSING frontend-slides',r.stdout)
            r=subprocess.run(['bash',str(ROOT/'scripts/setup.sh')],env=env,capture_output=True,text=True,check=True)
            self.assertIn('No software was installed',r.stdout)
    def test_invalid_pptx(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.pptx'
            p.write_bytes(b'invalid')
            self.assertTrue(validator.check(p)['errors'])
    def test_duplicate_and_dtd(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'bad.pptx'
            with warnings.catch_warnings():
                warnings.simplefilter('ignore',UserWarning)
                with zipfile.ZipFile(p,'w') as z:
                    z.writestr('a.xml','<x/>')
                    z.writestr('a.xml','<x/>')
            self.assertIn('Duplicate',validator.check(p)['errors'][0])
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('a.xml','<!DOCTYPE x [<!ENTITY e "example">]><x>&e;</x>')
            self.assertTrue(any('DTD/entity' in x for x in validator.check(p)['errors']))
    def test_minimal_fixture(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'fixture.pptx'
            ns='http://schemas.openxmlformats.org/presentationml/2006/main'
            with zipfile.ZipFile(p,'w') as z:
                z.writestr('[Content_Types].xml','<Types/>')
                z.writestr('_rels/.rels','<Relationships/>')
                z.writestr('ppt/presentation.xml',f'<p:presentation xmlns:p="{ns}"><p:sldIdLst><p:sldId/></p:sldIdLst><p:sldSz cx="100" cy="100"/></p:presentation>')
                z.writestr('ppt/slides/slide1.xml',f'<p:sld xmlns:p="{ns}"><p:cSld><p:spTree/></p:cSld></p:sld>')
            r=validator.check(p)
            self.assertEqual(r['errors'],[])
            self.assertEqual(r['slides'],1)

if __name__=='__main__':
    unittest.main()
