import sys
import random
from pyfiglet import Figlet

figlet = Figlet()
fonts = figlet.getFonts()

if len(sys.argv)==1:
    f = random.choice(fonts)
elif len(sys.argv)==3:
    if sys.argv[1] in ["-f","--font"] and sys.argv[2] in fonts:
        f = sys.argv[2]
    else:
        sys.exit("FORMAT EORROR")
else:
    sys.exit("INPUT EORROR")

figlet.setFont(font=f)

s = input("Input: ")
print("Output:\n",figlet.renderText(s))