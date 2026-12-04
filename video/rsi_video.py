import math, subprocess
from PIL import Image, ImageDraw, ImageFont
W,H,FPS,T=1280,720,25,5
F=lambda s,b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSans{'-Bold' if b else ''}.ttf",s)
steps=["IA v {g}","analyse ses\nlimites","conçoit une\nmeilleure IA","IA v {g1}"]
cx,cy,R=330,430,165
pos=[(cx+R*math.cos(a),cy+R*math.sin(a)) for a in (-math.pi/2,0,math.pi/2,math.pi)]
gx0,gx1,gy0,gy1=700,1200,230,620
ff=subprocess.Popen(["ffmpeg","-y","-loglevel","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-",
  "-c:v","libx264","-pix_fmt","yuv420p","-crf","23","/home/user/Mon1erRepo/video/rsi_5s.mp4"],stdin=subprocess.PIPE)
N=FPS*T
for f in range(N):
    t=f/N; im=Image.new("RGB",(W,H),(15,18,28)); dr=ImageDraw.Draw(im)
    dr.text((60,35),"RSI : Recursive Self-Improvement",font=F(42,True),fill="white")
    dr.text((60,100),"Une IA qui améliore l'IA qui lui succède, et la boucle recommence",font=F(24),fill=(170,180,200))
    # boucle : 1 tour par seconde, accélère légèrement
    turns=min(5,5*t**0.8); ph=turns%1; gen=int(turns)+1
    dr.ellipse([cx-R,cy-R,cx+R,cy+R],outline=(70,80,110),width=3)
    for i,(x,y) in enumerate(pos):
        act=int(ph*4)==i
        dr.rounded_rectangle([x-95,y-38,x+95,y+38],12,fill=(40,90,170) if act else (30,35,55),outline=(90,170,255),width=2)
        txt=steps[i].format(g=gen,g1=gen+1)
        dr.multiline_text((x,y),txt,font=F(20,True),fill="white",anchor="mm",align="center")
    a=-math.pi/2+ph*2*math.pi; dr.ellipse([cx+R*math.cos(a)-9,cy+R*math.sin(a)-9,cx+R*math.cos(a)+9,cy+R*math.sin(a)+9],fill=(255,200,60))
    # courbe de capacité par génération (illustrative)
    dr.line([gx0,gy1,gx1,gy1],fill=(120,130,160),width=2); dr.line([gx0,gy0,gx0,gy1],fill=(120,130,160),width=2)
    dr.text((gx0,gy1+12),"générations",font=F(20),fill=(170,180,200))
    dr.text((gx0+10,gy0-35),"capacité",font=F(20),fill=(170,180,200))
    pts=[(gx0+u/5*(gx1-gx0), gy1-(math.exp(1.0*u)-1)/(math.exp(5)-1)*(gy1-gy0)) for u in [k*turns/100 for k in range(101)]]
    dr.line(pts,fill=(255,200,60),width=5)
    dr.text((gx1-160,gy1+12),"(scénario hypothétique)",font=F(16),fill=(130,140,160),anchor="la")
    ff.stdin.write(im.tobytes())
ff.stdin.close(); ff.wait()
