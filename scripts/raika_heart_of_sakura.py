#!/usr/bin/env python3
"""Original RAIKA promotional edit from canonical site artwork.
No generative character changes: only proportional zoom/pan, titles, light and music.
"""
from pathlib import Path
import os, math, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'assets/marketing/reel-heart-sakura-2026-12-07'
OUT.mkdir(parents=True,exist_ok=True)
FPS=24
W,H=1080,1920
DURATIONS=[3,3,3,3,3,5]
SCORE=OUT/'original_sakura_score.mp3'
FRAMES=sum(DURATIONS)*FPS
GOLD=(226,185,115); CREAM=(250,242,225)
FONT_SANS='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
FONT_SANS_BOLD='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
FONT_SERIF='/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf'
font_cache={}
def font(path,size):
    key=(path,size)
    if key not in font_cache:font_cache[key]=ImageFont.truetype(path,size)
    return font_cache[key]

def clamp(x,a=0,b=1):return max(a,min(b,x))
def smooth(t):
    t=clamp(t)
    return t*t*(3-2*t)

def text_center(draw,xy,s,ft,fill,spacing=0):
    # Text is centered geometrically and retains its source accents.
    draw.text(xy,s,font=ft,fill=fill,anchor='mm',stroke_width=1,stroke_fill=(0,0,0,0))

def bg_image(color):
    # Layered deep green and warm light, consistent across the entire reel.
    a=np.array(color,dtype=np.float32)
    yy,xx=np.mgrid[0:H,0:W]
    yy=yy.astype('float32')/H
    xx=xx.astype('float32')/W
    radial=np.exp(-(((xx-.54)/.55)**2+((yy-.40)/.48)**2)*1.7)
    dark=np.array([6,15,15],dtype=np.float32)
    warm=np.array([a[0],a[1],a[2]],dtype=np.float32)
    grad=dark[None,None,:]*(1-radial[:,:,None]*.75)+warm[None,None,:]*radial[:,:,None]*.75
    vignette=1-.35*np.clip((((xx-.50)/.74)**2+((yy-.52)/.83)**2),0,1)
    grad=np.clip(grad*vignette[:,:,None],0,255).astype('uint8')
    return Image.fromarray(grad,'RGB').convert('RGBA')

SCENES=[
    {'name':'OPENING','src':None,'role':'','lines':['WHAT MAKES','A VILLAGE WORTH','PROTECTING?'],'color':(42,79,72)},
    {'name':'KOMUGI','src':'world-characters/komugi/portrait.png','role':'THE VILLAGE BAKER','lines':['THE HANDS THAT','FEED US.'],'color':(117,73,49)},
    {'name':'GEIJUTSUKA','src':'world-characters/lantern-artisan/lantern-artisan-portrait.webp','role':'THE LANTERN ARTISAN','lines':['THE LIGHT THAT','GUIDES US HOME.'],'color':(117,86,45)},
    {'name':'TANZŌ','src':'world-characters/tanzo/tanzo-portrait.webp','role':'THE BLACKSMITH','lines':['THE HANDS THAT','BUILD OUR FUTURE.'],'color':(105,45,32)},
    {'name':'HIKARI','src':'guard-characters/hikari-inoziama-guard-display-20261130.png','role':'CAPTAIN OF THE GUARD','lines':['BETWEEN DANGER','AND HOME.'],'color':(42,68,91)},
    {'name':'RAIKA','src':'raika-canonical-user-20261107.png','role':'THE LEGACY OF REISHIN','lines':['THIS IS WHAT','STRENGTH IS FOR.'],'color':(113,86,46)}]

for sc in SCENES:
    sc['background']=bg_image(sc['color'])
    if sc['src']:
        img=Image.open(ROOT/sc['src']).convert('RGBA')
        # Use the original, exact source art; no transformations other than proportionally sizing it.
        sc['portrait']=img
    else:sc['portrait']=None

def draw_scene(index,local_t):
    sc=SCENES[index]
    frame=sc['background'].copy()
    d=ImageDraw.Draw(frame,'RGBA')
    t=clamp(local_t/DURATIONS[index])
    # Original calligraphic sun ring and floating blossom motes, never over faces.
    cx=540+int(16*math.sin(2*math.pi*t));cy=710
    d.ellipse((cx-335,cy-335,cx+335,cy+335),outline=(207,110,78,53),width=16)
    for k in range(14):
        px=(97+k*113+int(11*math.sin(t*5+k)))%W
        py=(135+k*139+int(32*t*(1.8+k%3)))%H
        sz=3+(k%4)
        d.ellipse((px-sz,py-sz,px+sz,py+sz),fill=(231,187,136,35+k%4*12))
    if sc['portrait'] is not None:
        src=sc['portrait']
        eased=smooth(t)
        # A gentle 3.5% dolly-in; identity, outfit, colors and facial structure unchanged.
        maxheight=1280 if index==5 else 1285
        maxwidth=1020
        base=min(maxheight/src.height,maxwidth/src.width)
        scale=base*(1.0+.035*eased)
        sz=(max(1,round(src.width*scale)),max(1,round(src.height*scale)))
        portrait=src.resize(sz,Image.Resampling.LANCZOS)
        shift_x=round(22*(eased-.5)*(1 if index%2 else -1))
        px=(W-portrait.width)//2+shift_x
        py=95+round(20*(1-eased))+(1300-portrait.height)//2
        frame.alpha_composite(portrait,(px,py))
        # Dark lower ink wash ensures readable text without covering the face.
        ink=Image.new('RGBA',(W,H),(0,0,0,0))
        idraw=ImageDraw.Draw(ink,'RGBA')
        for y in range(1150,1740,6):
            alpha=int(218*smooth((y-1150)/400))
            idraw.rectangle((0,y,W,min(H,y+6)),fill=(3,10,11,alpha))
        frame.alpha_composite(ink)
        d=ImageDraw.Draw(frame,'RGBA')
        alpha=round(255*smooth((local_t-.32)/.45))
        txtalpha=min(alpha,255)
        name_size=72 if len(sc['name'])<9 else 59
        text_center(d,(540,1270),sc['name'],font(FONT_SERIF,name_size),(*GOLD,txtalpha))
        text_center(d,(540,1350),sc['role'],font(FONT_SANS,27),(*CREAM,round(txtalpha*.90)))
        d.line((410,1392,670,1392),fill=(*GOLD,round(txtalpha*.72)),width=4)
        for j,line in enumerate(sc['lines']):
            fsize=59 if len(line)<16 else 52
            text_center(d,(540,1467+80*j),line,font(FONT_SERIF,fsize),(*CREAM,txtalpha))
        if index==5:
            # CTA remains clear of the bottom UI-safe area.
            d.rounded_rectangle((143,1590,937,1686),radius=18,fill=(201,156,82,txtalpha))
            text_center(d,(540,1638),'READ THE FREE COMIC',font(FONT_SANS_BOLD,36),(14,25,21,txtalpha))
            text_center(d,(540,1730),'LINK IN BIO',font(FONT_SANS_BOLD,26),(*CREAM,txtalpha))
        else:
            text_center(d,(540,1665),'RAIKA · THE LEGACY OF REISHIN',font(FONT_SANS,24),(*GOLD,round(txtalpha*.92)))
    else:
        alpha=round(255*smooth((local_t-.22)/.50))
        # Single high-contrast hook without a redundant logo or boxed media layout.
        d.arc((210,390,870,1050),start=55,end=345,fill=(198,81,60,round(alpha*.7)),width=33)
        text_center(d,(540,540),'SAKURA VILLAGE',font(FONT_SANS_BOLD,34),(*GOLD,alpha))
        for j,line in enumerate(sc['lines']):
            fontsize=69 if len(line)<16 else 62
            text_center(d,(540,760+j*110),line,font(FONT_SERIF,fontsize),(*CREAM,alpha))
        d.line((336,1140,744,1140),fill=(*GOLD,alpha),width=5)
        text_center(d,(540,1490),'THE HEART OF SAKURA',font(FONT_SANS_BOLD,31),(*GOLD,alpha))
    # Transition dip to black avoids abrupt unfinished cuts.
    fadestart=smooth(local_t/.23)
    fadeend=smooth((DURATIONS[index]-local_t)/.19)
    opacity=min(fadestart,fadeend)
    if opacity<1:
        dark=Image.new('RGBA',(W,H),(1,5,5,round(255*(1-opacity))))
        frame.alpha_composite(dark)
    return frame.convert('RGB')

if not SCORE.exists():raise SystemExit('Missing original_sakura_score.mp3')
cmd=['ffmpeg','-y','-hide_banner','-loglevel','error','-f','rawvideo','-vcodec','rawvideo','-s',f'{W}x{H}','-pix_fmt','rgb24','-r',str(FPS),'-i','pipe:0','-i',str(SCORE),'-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t',str(sum(DURATIONS)),'-movflags','+faststart',str(OUT/'heart_of_sakura_reel_20s.mp4')]
proc=subprocess.Popen(cmd,stdin=subprocess.PIPE)
selected=[];offset=0
for i,duration in enumerate(DURATIONS):
    for j in range(duration*FPS):
        t=j/FPS
        im=draw_scene(i,t)
        if j==duration*FPS//2:
            selected.append(im.copy().resize((270,480),Image.Resampling.LANCZOS))
        try:proc.stdin.write(im.tobytes())
        except BrokenPipeError:raise RuntimeError('ffmpeg terminated unexpectedly')
    print('Rendered',i+1,'/',len(DURATIONS),sc['name'] if False else SCENES[i]['name'],flush=True)
proc.stdin.close()
code=proc.wait()
if code:raise RuntimeError(f'ffmpeg exit {code}')
# Visual inspection sheet for QA and inclusion in the site-media folder.
sheet=Image.new('RGB',(270*3,480*2),(14,22,20))
for k,im in enumerate(selected):sheet.paste(im,((k%3)*270,(k//3)*480))
sheet.save(OUT/'heart_of_sakura_preview.jpg',quality=88,optimize=True)
print('Saved',OUT/'heart_of_sakura_reel_20s.mp4',os.path.getsize(OUT/'heart_of_sakura_reel_20s.mp4'),flush=True)
