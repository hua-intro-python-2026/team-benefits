"""A first test, so that `python -m pytest` has something to run.

From week 2 you add your own test files here, named test_<something>.py.
"""

import app


def test_app_package_imports():
    assert app is not None
