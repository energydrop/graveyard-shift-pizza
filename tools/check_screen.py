# Fails when a screenshot is blank or still shows the launch logo.  python3 check_screen.py picture.png
import sys
from PIL import Image
im = Image.open(sys.argv[1]).convert('RGB').resize((160, 160))
on = [[max(im.getpixel((x, y))) > 45 for x in range(160)] for y in range(160)]
lit = sum(map(sum, on)) / 25600
rows = sum(map(any, on)) / 160
print(f'{sys.argv[1]}: lit {lit:.1%}, rows with something on them {rows:.0%}')
sys.exit(0 if lit > .02 and rows > .11 else 1)
