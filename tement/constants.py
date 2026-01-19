import os

VER = "v0.2"
FILE_NAME = os.path.basename(__file__)[:-3]
DIRECTORY = f"{__file__[:(-len(os.path.basename(__file__))-1)]}"

class Keys:
    ENTER = b"\r"
    ESCAPE = b"\x1b"
    ARROW_UP = b"H"
    ARROW_DOWN = b"P"