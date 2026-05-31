import os, json
from threading import Thread

from tement.ui.screen import build
from tement.utils.screen import handleFormat, handleSize
from tement.constants import DIRECTORY, FILE_NAME
from tement import globals as g

"""
if not os.path.exists(f"{__file__[:(-len(os.path.basename(__file__))-1)]}/data/{FILE_NAME}"):
    clearScreen()
    print("This NTE doesn\'t have any data! Have you managed it correctly through the NTEM file?")
    time.sleep(6)
    exit()
"""

settings = json.load(open(f"{DIRECTORY}/data/{FILE_NAME}/Settings.ntec"))

g.current = 1
g.currentStyle = 0
g.width = os.get_terminal_size().columns
g.length = os.get_terminal_size().lines
g.resizeFlag = False
g.title = settings["title"]

threadSize = Thread(target=handleSize, daemon=True)

def run():
    threadSize.start()

    handleFormat()

    build("root")