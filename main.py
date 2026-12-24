from pathlib import Path

import webview

import gui
from gui import core

gui_files = Path(__file__).parent / "gui"
home = gui_files / "index.html"
logo = gui_files / "icons" / "tool-case.svg"

state = gui.state
print("Loading...", end="\r", flush=True)


def on_maximize():
    state["max"] = True


def on_restore():
    state["max"] = False


class Api:
    def __init__(self):
        self.gui = gui
        self.core = core

    def minimize(self):
        window.minimize()  # ty: ignore[missing-union-attribute]
        print("Minimize function ran")

    def toggle_maximize(self, mode="auto"):
        if (state["max"] or mode == "restore") and mode != "maximize":
            window.restore()  # ty: ignore[missing-union-attribute]
            print("Maximize function ran (restored)")
        else:
            window.maximize()  # ty: ignore[missing-union-attribute]
            print("Maximize function ran (maximized)")

    def close(self):
        window.destroy()  # ty: ignore[missing-union-attribute]
        print("Close function ran")


js_api = Api()

window = webview.create_window(
    title="tools",
    url=str(home),
    js_api=js_api,
    frameless=True,
    easy_drag=False,
    resizable=True,
    transparent=False,  # I don't think this is supported on windows
    text_select=False,  # Causes some wierd stuff when dragging the window
    # with `frameless=True`
    draggable=False,  # Enable this to drag and drop files
    # (needs some other complex functions for `draggable` to work)
)
if window is None:
    raise RuntimeError("Failed to create WebView window")

core.window = window  # For other files to access the window object

window.events.before_show += lambda: print("GUI Loading...", end="\r")
window.events.shown += lambda: print(
    # don't use window.events.loaded as it prints this
    # even when going to another page (clicking a link)
    "GUI opened in another window",
    "\nPress the close button in the GUI, press 'Ctrl'+'C' in this terminal",
    "or close this terminal to end the program\n",
    flush=True,
)
window.events.closed += lambda: print("Window destroyed")
window.events.maximized += on_maximize
window.events.restored += on_restore

webview.start(gui="qt", debug=False, icon=str(logo))
print("WebView event loop ended")
