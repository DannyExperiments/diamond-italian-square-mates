"""Draw the affine partition in physical cell coordinates; requires Pillow."""
from math import cos, sin, pi
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

COLORS = ['#006d78','#d56b2c','#7275b3','#64853f','#ad5278']
ORDER = 5


def fold(i):
    return i // 2 if i % 2 == 0 else -(i // 2) - 1


def plane(i, j):
    return (fold(j) - 2*fold(i)) % ORDER


def draw(frame):
    im = Image.new('RGB',(840,440),'#f8f6ef')
    canvas = ImageDraw.Draw(im)
    angle = .37 + .42 * sin(frame*2*pi/60)
    depth = 1 - abs(1 - frame/30)
    spread = max(0, min(1, (depth-.1)/.65))

    def project(i,j,t):
        i,j = i-2,j-2
        return (565+36*(i*cos(angle)-j*sin(angle)),
                306+15*(i*sin(angle)+j*cos(angle))-37*t*spread)
    def label(x,y,s,size,color='#19363d'):
        canvas.text((x,y),s,fill=color,font=ImageFont.load_default(size=size))
    label(24,27,'One mate, five planes',31)
    label(25,88,'Order 5  ·  fixed diamond',18)
    label(25,128,'Each color is a permutation:',17)
    label(25,153,'one cell in each row and column.',17)
    label(25,201,'Lift each cell to its plane.',17)
    label(25,229,'Lower the planes again:',17)
    label(25,254,'all 25 cells are covered once.',17)
    for t,color in enumerate(COLORS):
        x=30+t*46
        canvas.rounded_rectangle((x,318,x+32,350),radius=5,fill=color)
        label(x+11,324,str(t),17,'white')
    label(25,360,'Plane index',15)
    for t in range(5):
        if t and spread<.035:
            continue
        for i in range(6):
            for start,end in [((i-.5,-.5),(i-.5,4.5)),((-.5,i-.5),(4.5,i-.5))]:
                canvas.line([project(*start,t),project(*end,t)],fill='#c8d1cc',width=1)
        for i in range(5):
            for j in range(5):
                if plane(i,j)==t or (spread<.035 and t==0):
                    level=plane(i,j)
                    canvas.polygon([project(i+di,j+dj,t) for di,dj in
                        [(-.39,-.39),(.39,-.39),(.39,.39),(-.39,.39)]],fill=COLORS[level])
    label(493,408,'Row × column × mate plane',16)
    return im


if __name__ == '__main__':
    frames=[draw(i) for i in range(60)]
    frames[0].save(Path(__file__).with_name('guide.gif'),save_all=True,
        append_images=frames[1:],duration=85,loop=0,disposal=2)
