"""Local, source-bound material refinement. No network or model operations."""
from pathlib import Path
from collections import defaultdict
from PIL import Image, ImageSequence, ImageChops
import hashlib
import json
import math
import posixpath
import re
import shutil
import resource
import sys

from .runtime import context, relative

POLICY = {'long_edge': 2000, 'enlarge_bitmap': False, 'png_compress_level': 9,
          'bitmap_resize_min_scale': 0.75, 'tile_overlap_pixels': 32,
          'pdf_render_scale': 2.5, 'workers': 1, 'automatic_character_truncation': False,
          'semantic_selection': 'reviewed task/source boundaries only',
          'uncertain_content': 'retain', 'numeric_recalculation': False,
          'native_token_counts': False, 'paid_calls': 0}

def sha(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def peak_rss_bytes():
    value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    return value if sys.platform == 'darwin' else value * 1024

def encoded(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(',', ':')).encode()

def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')

def slug(value):
    value = re.sub(r'[^\w.-]+', '_', str(value), flags=re.UNICODE).strip('_.')
    return value[:100] or 'material'

def normalize_text(value):
    return re.sub(r'\s+', '', value)

def local(tag):
    return tag.rsplit('}', 1)[-1]

def image_reference(output, document):
    """Link the actual case-relative output, including cross-folder pixel reuse."""
    target, markdown = relative(str(output)), relative(str(document))
    return 'Image: ' + posixpath.relpath(target.as_posix(), markdown.parent.as_posix())

def tiles(length, maximum=2000, overlap=32):
    if length <= maximum:
        return [(0, length)]
    starts = [0]
    while starts[-1]+maximum<length:
        starts.append(starts[-1]+maximum-overlap)
    return [(s, min(s + maximum, length)) for s in starts]

class CaseWriter:
    def __init__(self, case, domain, manifest, *, resume=False):
        self.case, self.domain, self.manifest = case, domain, manifest
        self.source_dir = context().source / 'materials' / domain / case
        self.output_dir = context().stage / 'materials' / domain / case
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.entries = []
        self.transforms = []
        self.exceptions = []
        self.image_hashes = {}
        self.output_paths = set()
        self.pdf_pages = []
        self.cell_checks = []

    def folder(self, item):
        rel = Path(item['path'])
        return rel.parent / (slug(rel.stem) + '__refine')

    def register(self, relative, source, locator, kind='text', **extra):
        relative = Path(relative).as_posix()
        if relative in self.output_paths:
            raise ValueError('Duplicate output path: ' + relative)
        path = self.output_dir / relative
        entry = {**source, 'path': relative, 'sha256': sha(path), 'bytes': path.stat().st_size}
        for key in ('representation_of', 'readable_representation', 'source_rows', 'source_sheet'):
            entry.pop(key, None)
        if relative != source['path'] or entry['sha256'] != source['sha256']:
            entry.update(derived_from=source['sha256'], original_sha256=source['sha256'],
                         original_filename=source.get('original_filename', Path(source['path']).name),
                         representation='refine-text-visual-1', provenance_transform=kind)
        if kind == 'image':
            entry.update(role='asset', roles=['asset'])
        entry.update(extra)
        self.entries.append(entry)
        self.output_paths.add(relative)
        self.transforms.append({'source': source['path'], 'source_sha256': source['sha256'],
                                'output': relative, 'output_sha256': entry['sha256'],
                                'kind': kind, 'locator': locator})
        return relative

    def text(self, relative, value, source, locator, **extra):
        relative=Path(relative)
        path = self.output_dir / relative
        rendered=(value.rstrip()+'\n').encode('utf-8')
        if relative.as_posix() in self.output_paths:
            if path.read_bytes()!=rendered:
                raise ValueError('Conflicting output path: '+relative.as_posix())
            self.transforms.append({'source':source['path'],'source_sha256':source['sha256'],
                                    'output':relative.as_posix(),'output_sha256':sha(path),
                                    'kind':'identical_text_reused','locator':locator})
            return relative.as_posix()
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(rendered)
        return self.register(relative, source, locator, **extra)

    def copy(self, source, *, fallback_reason=None):
        rel = source['path']
        target = self.output_dir / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(self.source_dir / rel, target)
        self.register(rel, source, {'source_file': rel}, kind='unchanged')
        if fallback_reason:
            self.exceptions.append({'source': rel, 'action': 'original_retained', 'reason': fallback_reason})

    def picture(self, im, relative_base, source, locator, *, native_jpeg=None, force_tiles=False):
        """Keep at most one bitmap in memory; retain exact pixels when tiling."""
        im.load()
        if im.mode in ('I;16', 'I;16B', 'I;16L', 'I', 'F'):
            raise ValueError('High-bit-depth bitmap needs a source-preserving fallback')
        if im.mode == 'P' or 'A' in im.getbands():
            rgba = im.convert('RGBA')
            white = Image.new('RGBA', rgba.size, 'white')
            white.alpha_composite(rgba)
            image = white.convert('RGB')
            rgba.close(); white.close()
        else:
            image = im.convert('RGB')
        original_size = image.size
        scale = min(1.0, POLICY['long_edge'] / max(image.size))
        tiled = max(image.size) > POLICY['long_edge'] and (force_tiles or scale < POLICY['bitmap_resize_min_scale'])
        if not tiled and scale < 1:
            resized = image.resize((max(1, round(image.width * scale)), max(1, round(image.height * scale))), Image.Resampling.LANCZOS)
            image.close(); image = resized
        xs = tiles(image.width) if tiled else [(0, image.width)]
        ys = tiles(image.height) if tiled else [(0, image.height)]
        result = []
        for yi, (top, bottom) in enumerate(ys):
            for xi, (left, right) in enumerate(xs):
                part = image.crop((left, top, right, bottom))
                key = hashlib.sha256(encoded(part.size) + part.tobytes()).hexdigest()
                here = {**locator, 'original_bitmap_size': original_size,
                        'resize_scale': scale if not tiled else 1,
                        'bitmap_crop': [left, top, right, bottom], 'pixel_sha256': key,
                        'tile_grid': [len(xs), len(ys)], 'tile_index': [xi, yi]}
                if key in self.image_hashes:
                    rel = self.image_hashes[key]
                    self.transforms.append({'source': source['path'], 'source_sha256': source['sha256'],
                                            'output': rel, 'kind': 'identical_pixels_reused', 'locator': here})
                else:
                    rel = str(relative_base) + (f'-tile-{yi+1}-{xi+1}' if tiled else '')
                    use_jpeg = native_jpeg is not None and scale == 1 and not tiled
                    rel += Path(native_jpeg).suffix.lower() if use_jpeg else '.png'
                    dest = self.output_dir / rel
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if use_jpeg:
                        shutil.copy2(native_jpeg, dest)
                    else:
                        part.save(dest, format='PNG', optimize=True, compress_level=9)
                    with Image.open(dest) as check:
                        check.load()
                        if not use_jpeg and (check.size != part.size or check.convert('RGB').tobytes() != part.tobytes()):
                            raise ValueError('PNG pixel roundtrip failed: ' + rel)
                    self.register(rel, source, here, kind='image')
                    self.image_hashes[key] = rel
                result.append(rel)
                part.close()
        image.close()
        return result

    def image_file(self, path, relative_base, source, locator):
        outputs = []
        with Image.open(path) as image:
            for n, frame in enumerate(ImageSequence.Iterator(image)):
                outputs.extend(self.picture(frame, str(relative_base) + (f'-frame-{n+1}' if getattr(image, 'n_frames', 1)>1 else ''),
                                            source, {**locator, 'frame': n},
                                            native_jpeg=path if Path(path).suffix.lower() in ('.jpg', '.jpeg') and n == 0 else None))
        return outputs

    def cleanup_partial(self, source_path):
        """Remove only this failed conversion's uncommitted generated artifacts."""
        affected = [t['output'] for t in self.transforms if t['source'] == source_path and t['kind'] != 'identical_pixels_reused']
        for rel in affected:
            path = self.output_dir / rel
            if path.is_file():
                path.unlink()
        self.entries = [e for e in self.entries if e['path'] not in affected]
        self.output_paths.difference_update(affected)
        self.transforms = [t for t in self.transforms if t['source'] != source_path]
        self.image_hashes = {k:v for k,v in self.image_hashes.items() if v not in affected}

    def finish(self):
        result = {**self.manifest, 'files': self.entries}
        write_json(context().stage / 'metadata' / 'manifests' / self.domain / (self.case + '.json'), result)
        report = {'case_id': self.case, 'domain': self.domain, 'transforms': self.transforms,
                  'exceptions': self.exceptions, 'pdf_pages': self.pdf_pages, 'cell_checks': self.cell_checks,
                  'outputs': len(self.entries), 'bytes': sum(e['bytes'] for e in self.entries)}
        write_json(context().audit / 'cases' / (self.case + '.json'), report)
        return report
