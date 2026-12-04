"""Check layer mechanics only; never approves artwork or photo alignment."""
import argparse
import json
from pathlib import Path
from PIL import Image


def inspect(path):
    with Image.open(path) as image:
        count = getattr(image, 'n_frames', 1)
        sizes, extrema, durations = set(), [], []
        for index in range(count):
            image.seek(index)
            frame = image.convert('RGBA')
            sizes.add(frame.size)
            extrema.append(frame.getchannel('A').getextrema())
            durations.append(int(image.info.get('duration', 0)))
        return {'file': str(path), 'format': image.format,
                'sizes': sorted(sizes), 'frames': count,
                'durationMs': sum(durations),
                'allFramesHaveTransparency': all(low == 0 for low, high in extrema),
                'hasVisibleContent': any(high > 0 for low, high in extrema)}


def check(decoration, contour):
    motion, outline = inspect(decoration), inspect(contour)
    errors = []
    if motion['format'] not in ('WEBP', 'GIF') or motion['frames'] < 2 or motion['durationMs'] <= 0:
        errors.append('Decoration must be a decodable WebP/GIF animation with positive duration.')
    if outline['format'] != 'PNG' or outline['frames'] != 1:
        errors.append('Contour must be a single-frame PNG for this check.')
    if len(motion['sizes']) != 1 or motion['sizes'] != outline['sizes']:
        errors.append('Layers must use the same constant canvas size.')
    for label, result in [('decoration', motion), ('contour', outline)]:
        if not result['allFramesHaveTransparency']:
            errors.append(f'{label}: expected transparent background in every frame.')
        if not result['hasVisibleContent']:
            errors.append(f'{label}: all pixels are invisible.')
    return {'technicalPassed': not errors, 'errors': errors,
            'decoration': motion, 'contour': outline,
            'artworkAccepted': False, 'layersVisuallyInspected': False,
            'deviceValidated': False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('decoration', type=Path)
    parser.add_argument('contour', type=Path)
    args = parser.parse_args()
    try:
        result = check(args.decoration, args.contour)
    except (OSError, ValueError, EOFError) as exc:
        result = {'technicalPassed': False, 'errors': [str(exc)], 'artworkAccepted': False}
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result['technicalPassed'] else 1)


if __name__ == '__main__':
    main()
