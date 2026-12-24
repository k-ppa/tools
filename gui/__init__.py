"""Functions to be passed through the `js_api` \
from the helper-python files for the gui each tool"""

from .home import setUp as setUp
from .home import state as state
from .pages import test_page  # noqa: F401

print("Loading", end="\r")
