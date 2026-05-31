import getch, tty, termios, sys

fd = sys.stdin.fileno()
oldSettings = termios.tcgetattr(fd)
tty.setraw(fd)

try:
    while True:
        key = getch.getch()
        if key == b'\x1b':
            key += getch.getch()
            if key == b'\x1b[':
                key += getch.getch()
        print(repr(key))
        if key == b'\x1b':
            break
finally:
    termios.tcsetattr(fd, termios.TCSADRAIN, oldSettings)