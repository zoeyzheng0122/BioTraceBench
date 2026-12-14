"""Recreate a source-bound Office or PDF conversion."""
from functools import lru_cache
from pathlib import Path
import shutil
from shutil import copyfile
from tempfile import TemporaryDirectory
from types import SimpleNamespace

from . import runtime
from .refine_common import CaseWriter


@lru_cache(maxsize=2)
def converted(domain, case, parent, source, identity, native_visual):
    with TemporaryDirectory() as temporary:
        folder = Path(temporary)
        previous = runtime._runtime
        runtime._runtime = SimpleNamespace(source=folder/'input', stage=folder/'output',
                                          audit=folder/'audit',
                                          office_bin=shutil.which("soffice"))
        try:
            writer = CaseWriter(case, domain, {})
            original = writer.source_dir/source
            original.parent.mkdir(parents=True, exist_ok=True)
            copyfile(parent, original)
            item = {'path': source.as_posix(), 'sha256': identity}
            extension = source.suffix.lower()
            if extension == '.pdf':
                from .refine_pdf import native_visual_pdf, process_pdf
                if native_visual:
                    native_visual_pdf(writer, item, 'Recorded native-page rendering')
                else:
                    process_pdf(writer, item)
            else:
                from .refine_office import excel, powerpoint, word
                {'.xlsx': excel, '.pptx': powerpoint, '.docx': word}[extension](writer, item)
            return {item['path']: (writer.output_dir/item['path']).read_bytes()
                    for item in writer.entries}
        finally:
            runtime._runtime = previous
