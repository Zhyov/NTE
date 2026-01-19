import os, json, time

from tement.utils.commands import clearScreen
from tement.constants import DIRECTORY, FILE_NAME
from tement.ui.screen import build

def handleSize():
    global width, length, resizeFlag
    while True:
        newWidth = os.get_terminal_size().columns
        newLength = os.get_terminal_size().lines
        if newWidth != width or newLength != length:
            width = newWidth
            length = newLength
            resizeFlag = True
        time.sleep(.001)

def handleFormat():
    global resizeFlag, width, length
    newWidth = os.get_terminal_size().columns
    newLength = os.get_terminal_size().lines
    if newWidth != width or newLength != length:
        width = newWidth
        length = newLength
        resizeFlag = True
    if resizeFlag:
        clearScreen()
        print("\033[H", end="")
        resizeFlag = False

def handleSelection(index: int, length: int, static: bool = False):
    if static: return 1
    if index < 1: return 1
    elif index > length: return length
    else: return index

def handleArrows(direction: str, length: int):
    global current
    if direction == "down": current = handleSelection(current + 1, length)
    elif direction == "up": current = handleSelection(current - 1, length)

def handleOption(type: str, index: int):
    if index == current:
        if type == "start": return " \033[7m"
        elif type == "end": return " \033[0m"
    else: return " "

def handleStyle(type: int):
    global currentStyle, styles
    return styles[currentStyle][type]

def handlePanelUpdate(file: str):
    dir1 = f"{DIRECTORY}\data\{file}\panels"
    dir2 = f"{DIRECTORY}\data\{FILE_NAME}\panels\{file}\{file}Manage.nteo"
    data = json.load(open(dir2))
    oldOptions = data["options"]
    oldFunctions = data["functions"]
    oldDescriptions = data["descriptions"]
    addOptions = []
    addFunctions = []
    addDescriptions = []
    panelCount = 0
    for panel in [x[2] for x in os.walk(dir1)][0]:
        panelData = json.load(open(f"{dir1}\{panel}"))
        panelCount += 1
        added = False
        for option in oldOptions:
            if option != f"{panelData["name"]} ({panel[:-5]})" and added == False:
                addOptions.append(f"{panelData["name"]} ({panel[:-5]})")
                addFunctions.append(f"goto {file}\{panel[:-5]}Manage")
                addDescriptions.append(f"Manage selected panel")
                added = True
    if panelCount > 0:
        for option in oldOptions:
            if option == "(Create root panel)":
                data["functions"][data["options"].index("(Create root panel)")] = f"goto {file}\{file}Create"
                data["descriptions"][data["options"].index("(Create root panel)")] = f"Create a non-root panel"
                data["options"][data["options"].index("(Create root panel)")] = "(Create panel)"
                handlePanelCreation(f"{DIRECTORY}\data\{FILE_NAME}\panels\{file}", f"{file}Create", f"Create panel for {file}", "option", None, None, None, ["Back"], [f"goto {file}\{file}Manage"], ["Go back to previous panel"])
    data["options"] = addOptions + oldOptions
    data["functions"] = addFunctions + oldFunctions
    data["descriptions"] = addDescriptions + oldDescriptions
    json.dump(data, open(dir2, "w"))
    json.load(open(f"{DIRECTORY}\data\{file}\Settings.ntec"))["panels"] = panelCount
    json.dump(json.load(open(f"{DIRECTORY}\data\{file}\Settings.ntec")), open(f"{DIRECTORY}\data\{file}\Settings.ntec", "w"))

def handlePanelCreation(dir: str, FILE_NAME: str, name: str, type: str, texts: list = None, inputString: str = None, command: str = None, options: list = None, functions: list = None, descriptions: list = None):
    if type != "settings": open(f"{dir}\{FILE_NAME}.nteo", "wb").close()
    if type == "option":
        json.dump({"name": name, "type": "option", "options": options, "functions": functions, "descriptions": descriptions}, open(f"{dir}\{FILE_NAME}.nteo", "w"))
    elif type == "text":
        json.dump({"name": name, "type": "text", "texts": texts, "functions": functions, "options": options, "descriptions": descriptions}, open(f"{dir}\{FILE_NAME}.nteo", "w"))
    elif type == "input":
        json.dump({"name": name, "type": "input", "texts": texts, "input": inputString, "command": command}, open(f"{dir}\{FILE_NAME}.nteo", "w"))
    elif type == "settings":
        open(f"{dir}\Settings.ntec", "wb").close()
        json.dump({"title": name, "panels": 0}, open(f"{dir}\Settings.ntec", "w"))

def handleCommand(command: str, inputReceived: str):
    global current
    current = 1
    message = command.split(" ")
    if message[0] == "goto":
        build(f"{inputReceived}\{inputReceived}Manage")
    elif message[0] == "createNTE":
        os.system(f"mkdir {DIRECTORY}\data\{inputReceived}")
        os.system(f"mkdir {DIRECTORY}\data\{inputReceived}\panels")
        os.system(f"mkdir {DIRECTORY}\data\{FILE_NAME}\panels\{inputReceived}")
        handlePanelCreation(f"{DIRECTORY}\data\{FILE_NAME}\panels\{inputReceived}", f"{inputReceived}Manage", f"Manage {inputReceived}", "option", None, None, None, ["(Create root panel)", "(Delete)", "Back"], [f"goto {inputReceived}\{inputReceived}Root", f"delete all {FILE_NAME} {inputReceived}", "goto root"], ["Create the panel that will always appear at the start", "Delete the NTE", "Go back to previous panel"])
        handlePanelCreation(f"{DIRECTORY}\data\{FILE_NAME}\panels\{inputReceived}", f"{inputReceived}Root", f"Main {inputReceived} Panel", "input", [f"What will you name {inputReceived}'s main panel?"], "> ", f"createRoot {inputReceived}")
        handlePanelCreation(f"{DIRECTORY}\data\{inputReceived}", None, inputReceived, "settings")
        handlePanelUpdate(inputReceived)
        build(f"{inputReceived}\{inputReceived}Manage")
    elif message[0] == "createRoot":
        handlePanelCreation(f"{DIRECTORY}\data\{message[1]}\panels", "root", inputReceived, "option", None, None, None, None, None)
        handlePanelUpdate(message[1])
        build(f"{message[1]}\{message[1]}Manage")
    elif message[0] == "createPanel":
        return