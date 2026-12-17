"""TrajMapQuick package."""

try:
    from ._version import version as __version__
except ImportError:
    # Fallback when running from source without build
    from importlib.metadata import version as _pkg_version, PackageNotFoundError
    try:
        __version__ = _pkg_version("tmquick")
    except PackageNotFoundError:
        __version__ = "0.0.0.dev0"

from .core.traj2pdb import traj2pdb
from .core.pdb2csv import pdb2csv  
from .core.trajmap import trajmap
from .core.csv2shift import shift
from .core.shift2graph import shift2graph
from .core.hotspot import detect_shifts
from .core.hotspot import create_submatrices
from .core.hotspot import plot_shift_regions
from .core.hotspot import slice_shifts
from .core.hotspot import plot_slice_regions
from .core.hotspot import plot_hotspot_regions
from .core.diff2graph import diff_map
from .core.average_trajmap import avg_trajmap
