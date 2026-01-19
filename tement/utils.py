import os

if os.name == "nt":
    def clearScreen(): os.system("cls")
else:
    def clearScreen(): os.system("clear")

