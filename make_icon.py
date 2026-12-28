from PIL import Image, ImageDraw
def make(size, path):
    s=4; img=Image.new('RGB',(size*s,size*s),(10,10,18)); d=ImageDraw.Draw(img); u=size*s/100
    d.rounded_rectangle([4*u,4*u,96*u,96*u],radius=18*u,fill=(18,18,32),outline=(255,193,7),width=max(1,int(2*u)))
    crown=[(22,68),(18,38),(38,52),(50,30),(62,52),(82,38),(78,68)]
    d.polygon([(x*u,y*u) for x,y in crown],fill=(255,193,7))
    d.rectangle([22*u,70*u,78*u,78*u],fill=(255,160,0))
    for x,y in [(18,33),(50,25),(82,33)]:
        d.ellipse([(x-5)*u,(y-5)*u,(x+5)*u,(y+5)*u],fill=(255,224,130))
    img.resize((size,size),Image.LANCZOS).save(path)
for name,size in [('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)]:
    make(size,f'android/app/src/main/res/mipmap-{name}/ic_launcher.png')
make(512,'store/icon-512.png'); print('icons done')
