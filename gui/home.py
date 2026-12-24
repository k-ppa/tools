from gui.core import window

state = {"min": False, "max": False}


def on_minimize():
    state["min"] = True
    window.evaluate_js('max.firstElementChild.src = "../../icons/maximize.svg";')  # ty: ignore[missing-union-attribute]
    print("Minimized")


def on_maximize():
    state["max"] = True
    window.evaluate_js('max.firstElementChild.src = "../../icons/minimize.svg";')  # ty: ignore[missing-union-attribute]
    print("Maximized")
    state["min"] = False


def on_restore():
    state["max"] = False
    if not state["min"]:
        window.evaluate_js(  # ty: ignore[missing-union-attribute]
            'max.firstElementChild.src = "../../icons/maximize.svg";'
        )
        print("Restored from maximized")
    else:
        print("Restored from minimized")
    state["min"] = False


def setUp():
    """To set up the functions that changes the value of `state` (dict)
    and change the maximize/restore icon in the titlebar"""

    print("setUp began running")
    if window is None:
        raise RuntimeError("Failed to create WebView window")

    window.events.maximized += on_maximize
    window.events.restored += on_restore
    window.events.minimized += on_minimize
    print("setUp ran")
