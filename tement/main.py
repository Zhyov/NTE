import os, json
from threading import Thread

from tement.ui.screen import build
from tement.utils.screen import handleFormat, handleSize
from tement.constants import DIRECTORY, FILE_NAME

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

settings = json.load(open(f"{DIRECTORY}\data\{FILE_NAME}\Settings.ntec"))

title = settings["title"]

threadSize = Thread(target=handleSize, daemon=True)

def run():
    threadSize.start()

    os.system("mode con: lines=37")
    handleFormat()

    build("root")