"""Core functions to be used by the different pages"""

import json
from pathlib import Path

from webview import Window

window: Window | None = None


def load_config(file: str) -> dict[str, str | dict]:
    """Loads the saved config from `config.json`
    Creates an empty json file and returns `{}` if no config file was found

    :param file: ALWAYS pass `__file__` as the value for 'file'
    """

    file_dir = Path(file).resolve().parent
    config_file = file_dir / "config.json"

    # Reading from file
    if config_file.is_file():
        with open(str(config_file)) as f:
            config = json.load(f)
            return config
    # Create new config file if no config file was found
    with open(str(config_file), "w") as new_f:
        new_f.write("{}")
        return {}


def save_config(file: str, config: dict[str, str | dict]) -> dict[str, str | dict]:
    """Saves the config to `config.json` and returns the old config
    Creates `config.json` and returns `{}` if no config file was found

    :param file: ALWAYS pass `__file__` as the value for 'file'
    :param config: Config to be saved to `config.json`
    """

    file_dir = Path(file).resolve().parent
    config_file = file_dir / "config.json"

    # Reading from file
    if config_file.is_file():
        with open(str(config_file)) as f1:
            old_config = json.load(f1)
    else:
        old_config = {}
    # Writing onto file
    with open(str(config_file), "w") as f2:
        json.dump(config, f2)
    return old_config


def load_icon(icon_name: str):
    """Loads the (lucide) svg icon from `gui/icons` and returns it as a string
    Returns `""` (empty string) if the icon was not found

    :param icon_name: The name of the icon in `gui/icons`
    """

    icon = Path(__file__).parent / "icons" / icon_name
    if not icon.is_file():
        return ""
    return icon.read_text()


def main() -> None:
    print("Hello from core.py")


if __name__ == "__main__":
    main()
