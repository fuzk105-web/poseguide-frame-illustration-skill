"""Read-only ZIP/IPA resource audit. Standard library only; no extraction or network."""
import argparse
import hashlib
import json
import plistlib
import re
import zipfile
from pathlib import PurePosixPath


def audit(path, expected_version=None, max_bytes=None, digests=(), scan_limit=8_000_000_000):
    expected = set(digests)
    if any(not isinstance(s, str) or not re.fullmatch(r'[0-9a-f]{64}', s) for s in expected):
        raise ValueError('Expected resource digests must be lowercase SHA-256 values')
    found = set()
    issues = []
    with zipfile.ZipFile(path) as archive:
        entries = archive.infolist()
        names = [i.filename for i in entries]
        if len(names) != len(set(names)):
            raise ValueError('Duplicate ZIP entry names')
        if len(entries) > 100000 or sum(i.file_size for i in entries) > scan_limit:
            raise ValueError('Archive exceeds bounded scan limits')
        if any('..' in PurePosixPath(n).parts or n.startswith('/') or '\\' in n for n in names):
            raise ValueError('Unsafe ZIP entry path')
        roots = [n[:-len('Info.plist')] for n in names
                 if n.startswith('Payload/') and n.count('/') == 2 and n.endswith('.app/Info.plist')]
        if len(roots) != 1:
            raise ValueError('Expected one top-level app Info.plist')
        root = roots[0]
        if archive.getinfo(root + 'Info.plist').file_size > 2_000_000:
            raise ValueError('Oversized Info.plist')
        info = plistlib.loads(archive.read(root + 'Info.plist'))
        members = [i for i in entries if i.filename.startswith(root) and not i.is_dir()]
        private_count = 0
        for item in members:
            leaf = PurePosixPath(item.filename).name.lower()
            if leaf.endswith(('.p8', '.p12', '.key')) or leaf in ('.env', 'credentials.json'):
                private_count += 1
            if expected:
                h = hashlib.sha256()
                with archive.open(item) as stream:
                    while chunk := stream.read(1024 * 1024):
                        h.update(chunk)
                if h.hexdigest() in expected:
                    found.add(h.hexdigest())
        from pathlib import Path
        size = Path(path).stat().st_size
        payload = sum(i.file_size for i in members)
        if expected_version is not None and info.get('CFBundleShortVersionString') != expected_version:
            issues.append('version-mismatch')
        if max_bytes is not None and (size > max_bytes or payload > max_bytes):
            issues.append('size-budget-exceeded')
        if expected - found:
            issues.append('missing-resource-digests')
        if private_count:
            issues.append('potential-private-file-names')
        return {
            'version': info.get('CFBundleShortVersionString'),
            'build': info.get('CFBundleVersion'),
            'bundleIdentifier': info.get('CFBundleIdentifier'),
            'ipaBytes': size, 'appPayloadBytes': payload,
            'requiredDigests': len(expected), 'foundDigests': len(found),
            'missingDigestCount': len(expected - found),
            'potentialPrivateFileCount': private_count,
            'issues': issues, 'passed': not issues,
            'limits': 'Static archive audit only; no signature, privacy completeness or physical-device acceptance.',
        }


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('ipa')
    p.add_argument('--expected-version')
    p.add_argument('--max-bytes', type=int)
    p.add_argument('--manifest', help='JSON with a sha256 array of required resource digests')
    p.add_argument('--scan-limit', type=int, default=8_000_000_000)
    a = p.parse_args()
    if a.scan_limit <= 0 or (a.max_bytes is not None and a.max_bytes <= 0):
        p.error('Byte limits must be positive')
    try:
        hashes = []
        if a.manifest:
            with open(a.manifest, encoding='utf-8') as f:
                value = json.load(f)
            hashes = value['sha256']
            if not isinstance(hashes, list):
                raise ValueError('Manifest sha256 must be an array')
        result = audit(a.ipa, a.expected_version, a.max_bytes, hashes, a.scan_limit)
        print(json.dumps(result, indent=2))
        return 0 if result['passed'] else 1
    except (OSError, ValueError, KeyError, TypeError, zipfile.BadZipFile, plistlib.InvalidFileException):
        print(json.dumps({'passed': False, 'error': 'Invalid, unreadable or unsupported archive/manifest'}))
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
