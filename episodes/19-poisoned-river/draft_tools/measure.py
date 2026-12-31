import re, sys
from PIL import ImageFont
F = "/home/user/Education-video/pipeline/fonts/"
MY = ImageFont.truetype(F + "NotoSansMyanmar-Bold.ttf", 125)
LAT = ImageFont.truetype(F + "Inter-Bold.otf", 125)
LATRUN = re.compile(r"[A-Za-z\u00C0-\u024F\u1E00-\u1EFF0-9'’.\-–]+(?:[ ][A-Za-zÀ-ỹ0-9'’.\-–]+)*")
def width(s):
    w = 0; pos = 0
    for m in LATRUN.finditer(s):
        w += MY.getlength(s[pos:m.start()])
        t = m.group(0)
        w += max(LAT.getlength(t), MY.getlength(t))
        pos = m.end()
    w += MY.getlength(s[pos:])
    return w
if __name__ == "__main__":
    for a in sys.argv[1:]:
        print(round(width(a)), a)
