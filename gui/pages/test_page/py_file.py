from webview import Window

from gui.core import window

a = f"\nHello from {__name__}.py"


def Min():
    print("Min function from", __name__, "ran")
    print("Type of variable window", type(window))
    print("\n window is of type")
    print("\tWindow -", isinstance(window, Window))
    print("\tNone -", isinstance(window, Window))
    window.minimize()  # ty: ignore[missing-union-attribute]
