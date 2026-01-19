import json, time

from tement.ui.elements import buildOption, buildText, buildInput
from tement.utils.screen import handleStyle
from tement.constants import DIRECTORY, FILE_NAME
from tement.main import width, title

def buildBorders(type: list, title: str = None):
    global width
    if "continue" not in type:
        if "merge" in type: print(f"{handleStyle(6)}{handleStyle(1) * (width - 2)}{handleStyle(7)}")
        else: print(f"{handleStyle(2)}{handleStyle(1) * (width - 2)}{handleStyle(3)}")
    if "title" in type and title: print(f"{handleStyle(0)}{title.center(width - 3)} {handleStyle(0)}")
    if "finish" in type:
        if "merge" in type: print(f"{handleStyle(6)}{handleStyle(1) * (width - 2)}{handleStyle(7)}")
        else: print(f"{handleStyle(4)}{handleStyle(1) * (width - 2)}{handleStyle(5)}")
    if "option" in type: print(f"{handleStyle(0)}{title} {handleStyle(0)}")

def build(load: str):
    try:
        panel = json.load(open(f"{DIRECTORY}\data\{FILE_NAME}\panels\{load}.nteo"))
        load = panel["name"]
        if panel["type"] == "option":
            buildOption(title, load, panel["options"], panel["functions"], panel["descriptions"])
        elif panel["type"] == "text":
            buildText(title, load, panel["texts"], panel["functions"], panel["options"], panel["descriptions"])
        elif panel["type"] == "input":
            buildInput(title, load, panel["texts"], panel["input"], panel["command"], "")
    except FileNotFoundError:
        print(f"Can\"t go to panel \"{load}\" because it wasn\"t found.")
        time.sleep(4)
        if load == "root":
            exit()
        build("root")