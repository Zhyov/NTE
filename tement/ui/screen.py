import json, time

from tement.ui.elements import buildOption, buildText, buildInput
from tement.constants import DIRECTORY, FILE_NAME
from tement import globals as g

def build(load: str):
    try:
        panel = json.load(open(f"{DIRECTORY}/data/{FILE_NAME}/panels/{load}.nteo"))
        load = panel["name"]
        if panel["type"] == "option":
            buildOption(g.title, load, panel["options"], panel["functions"], panel["descriptions"])
        elif panel["type"] == "text":
            buildText(g.title, load, panel["texts"], panel["functions"], panel["options"], panel["descriptions"])
        elif panel["type"] == "input":
            buildInput(g.title, load, panel["texts"], panel["input"], panel["command"], "")
    except FileNotFoundError:
        print(f"Can\'t go to panel \"{load}\" because it wasn\'t found.")
        time.sleep(4)
        if load == "root":
            exit()
        build("root")