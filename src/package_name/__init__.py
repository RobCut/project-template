"""Template package. Rename this folder and this docstring."""

from importlib.metadata import PackageNotFoundError, version

try:
    __version__ = version("package-name")
except PackageNotFoundError:  # not installed
    __version__ = "0+unknown"
