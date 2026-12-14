"""Paths for one source conversion."""
from pathlib import PurePosixPath

_runtime = None


def relative(value):
    path = PurePosixPath(value)
    if not value or path.is_absolute() or '..' in path.parts or '\\' in value:
        raise ValueError('Expected a package-relative path: '+str(value))
    return path


def context():
    if _runtime is None:
        raise RuntimeError('A source conversion directory is required')
    return _runtime
