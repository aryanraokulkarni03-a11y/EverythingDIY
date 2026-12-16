import importlib.util
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('updates', ROOT / 'skill/everythingdiy/scripts/check_updates.py')
updates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(updates)

class UpdateCheckTests(unittest.TestCase):
    def test_current_version(self):
        result = updates.check(lambda url: json.dumps({'tag_name': 'v0.3.2', 'draft': False, 'prerelease': False}))
        self.assertEqual(result['status'], 'bundled_current')

    def test_newer_returns_both_documents(self):
        def fetch(url):
            if url.endswith('/releases/latest'): return json.dumps({'tag_name': 'v0.4.0', 'draft': False, 'prerelease': False})
            if url.endswith('/SKILL.md'): return '---\nname: everythingdiy\n---\nUpdated'
            return '# Quality reference'
        result = updates.check(fetch)
        self.assertEqual(result['status'], 'newer_guidance')
        self.assertIn('Updated', result['skill_text'])
        self.assertIn('Quality', result['reference_text'])

    def test_offline_fallback(self):
        def offline(url): raise OSError('offline')
        self.assertEqual(updates.check(offline)['status'], 'bundled_fallback')

    def test_incomplete_release_fallback(self):
        def fetch(url):
            if url.endswith('/releases/latest'): return json.dumps({'tag_name': 'v0.4.0'})
            return ''
        self.assertEqual(updates.check(fetch)['status'], 'bundled_fallback')

    def test_malicious_tag_fallback(self):
        result = updates.check(lambda url: json.dumps({'tag_name': '../../bad'}))
        self.assertEqual(result['status'], 'bundled_fallback')

    def test_prerelease_not_used(self):
        result = updates.check(lambda url: json.dumps({'tag_name': 'v0.4.0', 'prerelease': True}))
        self.assertEqual(result['status'], 'bundled_fallback')

if __name__ == '__main__': unittest.main()
