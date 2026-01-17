'''
 ______   ______     __    __     ______     __   __     ______  
/\__  _\ /\  ___\   /\ "-./  \   /\  ___\   /\ "-.\ \   /\__  _\ 
\/_/\ \/ \ \  __\   \ \ \-./\ \  \ \  __\   \ \ \-.  \  \/_/\ \/ 
   \ \_\  \ \_____\  \ \_\ \ \_\  \ \_____\  \ \_\\"\_\    \ \_\ 
    \/_/   \/_____/   \/_/  \/_/   \/_____/   \/_/ \/_/     \/_/  v0.1

    by @Zhyov on GitHub
'''

# [ Modules ]
import os, time, json
from threading import Thread

# [ "File exists" test ]
if not os.path.exists(f'{__file__[:(-len(os.path.basename(__file__))-1)]}\data\{os.path.basename(__file__)[:-3]}'):
    os.system('cls')
    print("This NTE doesn\'t have any data! Have you managed it correctly through the NTEM file?")
    time.sleep(6)
    exit()

# [ Variables ]
# [[ Hard-coded ]]
# [[[ Functionality ]]]
current = 1
currentStyle = 0

# [[[ Console ]]]
width = os.get_terminal_size().columns
length = os.get_terminal_size().lines
resizeFlag = False

# [[ JSON variables ]]
directory = f'{__file__[:(-len(os.path.basename(__file__))-1)]}'
settings = json.load(open(f'{directory}\data\{fileName}\Settings.ntec'))

# [[[ Settings ]]]
title = settings["title"]

# [ Threads ]
threadSize = Thread(target=handleSize, daemon=True)
threadSize.start()

# [ Align console ]
os.system("mode con: lines=37")
handleFormat()

# [ Start ]
build("root")