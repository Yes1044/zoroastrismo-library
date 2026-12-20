# Genera los iconos de la app: llama de Atar sobre fondo oscuro (PIL).
import math, sys
from PIL import Image, ImageDraw
BG=(17,17,17); GOLD=(232,201,106); INNER=(176,141,87)
def flame(cx,cy,h,w,m=1.6,n=240):
    pts=[]
    for i in range(n+1):
        t=math.pi*2*i/n
        x=math.sin(t)*(math.sin(t/2)**m)
        y=-math.cos(t)
        pts.append((cx+x*w, cy+y*h))
    return pts
def draw(size,safe):
    S=size*4
    im=Image.new('RGB',(S,S),BG); d=ImageDraw.Draw(im)
    k=S*safe/2          # radio útil
    cx=S/2; cy=S/2-k*0.08
    d.polygon(flame(cx,cy-k*0.12,k*0.62,k*0.50),fill=GOLD)
    d.polygon(flame(cx,cy+k*0.06,k*0.34,k*0.26),fill=BG)
    d.polygon(flame(cx,cy+k*0.16,k*0.20,k*0.15),fill=INNER)
    # altar
    bw=k*0.62; by=cy+k*0.80
    d.rectangle([cx-bw,by,cx+bw,by+k*0.10],fill=GOLD)
    d.rectangle([cx-bw*0.62,by+k*0.10,cx+bw*0.62,by+k*0.34],fill=GOLD)
    d.rectangle([cx-bw*0.85,by+k*0.34,cx+bw*0.85,by+k*0.44],fill=GOLD)
    return im.resize((size,size),Image.LANCZOS)
out=sys.argv[1]
draw(512,0.80).save(out+'/icon-512.png')
draw(192,0.80).save(out+'/icon-192.png')
draw(512,0.58).save(out+'/icon-maskable-512.png')
draw(192,0.58).save(out+'/icon-maskable-192.png')
draw(64,0.80).save(out+'/../src/favicon64.png')
print('iconos listos')
