import os

if os.name == "nt":
    def clearScreen(): os.system("cls")
else:
    def clearScreen(): os.system("clear")

def resourcePath(relativePath):
    return os.path.join(os.path.abspath("."), relativePath)