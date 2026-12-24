from PIL import Image, ImageDraw, ImageFont
B="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
R="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
NAVY=(18,42,74); AMB=(201,138,42); BG=(243,244,246); INK=(17,24,39); GREY=(107,114,128)
ideas={1:"COVERAGE MAP",2:"DISTRICT PICKER",3:"NUMBERS + PROCESS"}
W=1440; PAD=28
for n in (1,2,3):
    a=Image.open(f"/downloads/con-{n}-a.png").convert("RGB")
    b=Image.open(f"/downloads/con-{n}-b.png").convert("RGB")
    head=86
    H=head+PAD+a.height+34+b.height+PAD
    c=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(c)
    d.rectangle([0,0,W,head],fill="white")
    fb=ImageFont.truetype(B,26); fs=ImageFont.truetype(B,13); fr=ImageFont.truetype(R,15)
    # badge
    cx,cy,r=W-PAD-22,head//2,22
    d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=NAVY)
    t=str(n); bb=d.textbbox((0,0),t,font=fb)
    d.text((cx-(bb[2]-bb[0])/2, cy-(bb[3]-bb[1])/2-3), t, font=fb, fill="white")
    # labels right-aligned (RTL order: badge, then OPTION n, then idea)
    label=f"OPTION {n}"
    bb=d.textbbox((0,0),label,font=fb)
    lx=cx-r-16-(bb[2]-bb[0])
    d.text((lx, head//2-(bb[3]-bb[1])/2-3), label, font=fb, fill=INK)
    bb2=d.textbbox((0,0),ideas[n],font=fs)
    d.text((lx-24-(bb2[2]-bb2[0]), head//2-8), ideas[n], font=fs, fill=AMB)
    d.rectangle([0,head,W,head+3],fill=(226,228,232))
    y=head+PAD
    c.paste(a,(0,y)); y+=a.height+34
    c.paste(b,(0,y))
    c.save(f"/downloads/con-{n}.png")
    print(n,c.size)
