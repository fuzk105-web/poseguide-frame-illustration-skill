"""Synthetic fixtures only; never opens a real application or contacts a service."""
import hashlib
import plistlib
import tempfile
import unittest
import zipfile
from pathlib import Path
from audit_ipa import audit


class AuditTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.file = Path(self.tmp.name) / 'fixture.ipa'

    def make(self, extras=()):
        with zipfile.ZipFile(self.file, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('Payload/Example.app/Info.plist', plistlib.dumps({
                'CFBundleShortVersionString': '1.0.0', 'CFBundleVersion': '1',
                'CFBundleIdentifier': 'com.example.camera'}))
            z.writestr('Payload/Example.app/resource.bin', b'accepted-resource')
            for name, data in extras:
                z.writestr(name, data)

    def test_matching_asset_and_identity(self):
        self.make()
        digest = hashlib.sha256(b'accepted-resource').hexdigest()
        r = audit(self.file, '1.0.0', 100000, [digest])
        self.assertTrue(r['passed'])
        self.assertEqual(r['foundDigests'], 1)

    def test_wrong_identity_and_missing_asset(self):
        self.make()
        r = audit(self.file, '2.0.0', digests=['0' * 64])
        self.assertEqual(set(r['issues']), {'version-mismatch', 'missing-resource-digests'})

    def test_size_and_private_filename(self):
        self.make([('Payload/Example.app/credentials.json', b'{}')])
        r = audit(self.file, max_bytes=1)
        self.assertIn('size-budget-exceeded', r['issues'])
        self.assertIn('potential-private-file-names', r['issues'])

    def test_uncompressed_scan_limit(self):
        self.make([('Payload/Example.app/large.bin', b'0' * 10000)])
        with self.assertRaises(ValueError):
            audit(self.file, scan_limit=1000)

    def test_path_traversal_rejected_without_extracting(self):
        self.make([('../outside', b'x')])
        with self.assertRaises(ValueError):
            audit(self.file)
        self.assertFalse((Path(self.tmp.name).parent / 'outside').exists())

    def test_multiple_apps_rejected(self):
        self.make([('Payload/Other.app/Info.plist', b'x')])
        with self.assertRaises(ValueError):
            audit(self.file)

    def test_invalid_digest(self):
        self.make()
        with self.assertRaises(ValueError):
            audit(self.file, digests=['bad'])


if __name__ == '__main__':
    unittest.main()
