import json

from tement.utils import clearScreen, handleStyle
from tement.constants import DIRECTORY, FILE_NAME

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

def buildInput(top: str, bottom: str, texts: list, inputString: str, command: str, typed: str = ""):
    global width, length, resizeFlag
    counter = 0
    chunkCounter = 0
    buildBorders(["title"], top)
    buildBorders(["title", "merge", "finish"], bottom)
    if resizeFlag:
        resizeFlag = False
        clearScreen()
        buildInput(top, bottom, texts, inputString, command)
    for text in texts:
        index = texts.index(text)
        if len(text) > width - 5:
            division = [text[i:i+(width - 5)] for i in range(0, len(text), (width - 5))]
            for chunk in division:
                buildBorders(["option", "continue"], f" {chunk}{" " * (width - len(chunk) - 5)} ")
                chunkCounter += 1
            chunkCounter += 1
        else:
            buildBorders(["option", "continue"], f" {texts[index]}{" " * (width - len(texts[index]) - 5)} ")
            counter += 1
        buildBorders(["continue", "title"], " ")
    buildBorders(["option", "continue"], f"{handleOption("start", 1)}{inputString + typed}{" " * (width - len(inputString + typed) - 5)}{handleOption("end", 1)}")
    for _ in range(length - (counter * 2) - chunkCounter - 8):
        buildBorders(["continue", "title"], " ")
    buildBorders(["continue", "finish"])
    detected = fetchKeys(None, None)
    letter = detected[1]
    if detected[0] == b"\r":
        clearScreen()
        handleCommand(command, typed)
    else:
        if letter != None: typed += letter
        clearScreen()
        buildInput(top, bottom, texts, inputString, command, typed)

def buildText(top: str, bottom: str, texts: list, functions: list, options: list = None, descriptions: list = None):
    global width, length, resizeFlag
    counter = 0
    chunkCounter = 0
    buildBorders(["title"], top)
    buildBorders(["title", "merge", "finish"], bottom)
    if resizeFlag:
        resizeFlag = False
        clearScreen()
        buildText(top, bottom, texts, functions, options, descriptions)
    for text in texts:
        index = texts.index(text)
        if len(text) > width - 5:
            division = [text[i:i+(width - 5)] for i in range(0, len(text), (width - 5))]
            for chunk in division:
                buildBorders(["option", "continue"], f" {chunk}{" " * (width - len(chunk) - 5)} ")
                chunkCounter += 1
            chunkCounter += 1
        else:
            buildBorders(["option", "continue"], f" {texts[index]}{" " * (width - len(texts[index]) - 5)} ")
            counter += 1
        buildBorders(["continue", "title"], " ")
    if options:
        extra = 5
        if not descriptions: extra = 6
        for option in options:
            index = options.index(option)
            buildBorders(["option", "continue"], f"{handleOption("start", index + 1)}{options[index]}{" " * (width - len(options[index]) - 5)}{handleOption("end", index + 1)}")
        for _ in range(length - (counter * 2) - chunkCounter - len(options) - extra):
            buildBorders(["continue", "title"], " ")
    else:
        extra = 8
        if not descriptions: extra = 7
        for _ in range(length - (counter * 2) - chunkCounter - extra):
            buildBorders(["continue", "title"], " ")
    if descriptions: buildBorders(["option", "continue"], f" {descriptions[current - 1]}{" " * (width - len(descriptions[current - 1]) - 5)} ")
    buildBorders(["continue", "finish"])
    if options:
        fetchKeys(options, functions)
        buildText(top, bottom, texts, functions, options, descriptions)
        clearScreen()
    else:
        fetchKeys(None)
        clearScreen()
        buildText(top, bottom, texts, descriptions)

def buildOption(top: str, bottom: str, options: list, functions: list, descriptions: list = None):
    global width, length, resizeFlag
    buildBorders(["title"], top)
    buildBorders(["title", "merge", "finish"], bottom)
    for option in options:
        index = options.index(option)
        buildBorders(["option", "continue"], f"{handleOption("start", index + 1)}{options[index]}{" " * (width - len(options[index]) - 5)}{handleOption("end", index + 1)}")
    extra = 8
    if not descriptions: extra = 7
    for _ in range(length - len(options) - extra):
        buildBorders(["continue", "title"], " ")
    if descriptions: buildBorders(["option", "continue"], f" {descriptions[current - 1]}{" " * (width - len(descriptions[current - 1]) - 5)} ")
    buildBorders(["continue", "finish"])
    if resizeFlag:
        resizeFlag = False
        clearScreen()
        buildOption(top, bottom, options, functions, descriptions)
    fetchKeys(options, functions)
    clearScreen()
    buildOption(top, bottom, options, functions, descriptions)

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