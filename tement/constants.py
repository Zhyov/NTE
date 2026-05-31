import os

VER = "v0.2"
FILE_NAME = "tement"
DIRECTORY = f"{__file__[:(-len(os.path.basename(__file__))-1)]}"

class Keys:
    ENTER = b"\r"
    ESCAPE = b"\x1b"
    ARROW_UP = b"\x1b[A"
    ARROW_DOWN = b"\x1b[B"