import os, json
from threading import Thread

"""
if not os.path.exists(f"{__file__[:(-len(os.path.basename(__file__))-1)]}\data\{os.path.basename(__file__)[:-3]}"):
    os.system("cls")
    print("This NTE doesn\"t have any data! Have you managed it correctly through the NTEM file?")
    time.sleep(6)
    exit()
"""

current = 1
currentStyle = 0

width = os.get_terminal_size().columns
length = os.get_terminal_size().lines
resizeFlag = False

settings = json.load(open(f"{directory}\data\{fileName}\Settings.ntec"))

title = settings["title"]

threadSize = Thread(target=handleSize, daemon=True)
threadSize.start()

os.system("mode con: lines=37")
handleFormat()

build("root")