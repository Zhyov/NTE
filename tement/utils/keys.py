import json, os

from tement.utils.commands import clearScreen
from tement.utils.screen import handleArrows
from tement.constants import Keys, DIRECTORY
from tement import globals as g
if os.name == "nt":
    import msvcrt as getch
else:
    import getch as getch

def handleEnter(functions: str):
    from tement.ui.screen import build
    for function in functions:
        if functions.index(function) + 1 == g.current:
            g.current = 1
            message = function.split(" ")
            if message[0] == "goto":
                build(message[1])
            elif message[0] == "change":
                data = json.load(open(f"{DIRECTORY}/data/{message[1]}/{message[2]}.nteo"))
                data[message[3]] = message[4]
                json.dump(data, open(f"{DIRECTORY}/data/{message[1]}/{message[2]}.nteo", "w"))
            elif message[0] == "add":
                data = json.load(open(f"{DIRECTORY}/data/{message[1]}/{message[2]}.nteo"))
                data[message[3]].append(message[4])
                json.dump(data, open(f"{DIRECTORY}/data/{message[1]}/{message[2]}.nteo", "w"))
            elif message[0] == "create":
                location = f"{DIRECTORY}/data/{message[1]}/panels/{message[2]}.nteo"
                open(location, "wb").close()
                json.dump({"title": f"{message[2]}"}, open(location, "w"))
            elif message[0] == "delete":
                if message[1] == "file":
                    locationFile = f"{DIRECTORY}/data/{message[2]}/panels/{message[3]}.nteo"
                    os.system(f"rm {locationFile}")
                if message[1] == "all":
                    locationFolder = f"{DIRECTORY}/data/{message[3]}"
                    os.system(f"rm -rf {locationFolder}")
                    locationFile = f"{DIRECTORY}/data/{message[2]}/panels/{message[3]}"
                    os.system(f"rm -rf {locationFile}")
                build("root")
            elif message[0] == "exit":
                exit()

def handleKeys(key, list: list, functions: list):
    if key == Keys.ARROW_UP and list != None: handleArrows("up", len(list))
    elif key == Keys.ARROW_DOWN and list != None: handleArrows("down", len(list))
    elif key == Keys.ENTER and functions != None:
        clearScreen()
        handleEnter(functions)
    elif key == Keys.ESCAPE:
        exit()

def fetchKeys(list: list, functions: list):
    key = getch.getch()
    if list == None and functions == None: return [key, chr(key)]
    else: handleKeys(repr(key), list, functions)