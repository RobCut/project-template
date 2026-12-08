"""Sanity test: the package imports and exposes a version string."""

import package_name


def test_import_and_version():
    assert isinstance(package_name.__version__, str)
    assert package_name.__version__
