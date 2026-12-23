#!/usr/bin/env python3
"""Generate the fictional 6-inch shipping sticker. Requires reportlab."""
import argparse, io, json, re
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit, parse_qsl, urlencode
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.graphics.barcode import qrencoder

ROOT=Path(__file__).resolve().parent
pdfmetrics.registerFont(TTFont("BarlowBold",str(ROOT/"fonts/BarlowCondensed_700Bold.ttf")))
BLUE=HexColor("#173e72"); RED=HexColor("#bf3342"); INK=HexColor("#172638")
GRAY=HexColor("#526173"); PALE=HexColor("#eaf0f7"); BLACK=HexColor("#101820")

def tracking_url(base,code):
    p=urlsplit(base)
    if p.scheme!="https" or not p.netloc or p.fragment:
        raise ValueError("Use an absolute HTTPS site URL without a fragment.")
    q=[(k,v) for k,v in parse_qsl(p.query,keep_blank_values=True) if k!="tracking"]
    return urlunsplit((p.scheme,p.netloc,p.path or "/",urlencode(q+[("tracking",code)]),""))

def label(c,x,y,url,code):
    # Local coordinates measured from the upper left, in points.
    c.saveState();c.translate(x,y)
    S=432
    def rect(a,b,w,h,color):
        c.setFillColor(color);c.rect(a,S-b-h,w,h,stroke=0,fill=1)
    def line(a,b,d,e,color=BLUE,width=1):
        c.setStrokeColor(color);c.setLineWidth(width);c.line(a,S-b,d,S-e)
    def txt(a,b,s,font="Helvetica",size=10,color=INK):
        c.setFillColor(color);c.setFont(font,size);c.drawString(a,S-b,s)
    def fit(a,b,s,width,font,size,color=INK):
        while pdfmetrics.stringWidth(s,font,size)>width and size>6:size-=.5
        txt(a,b,s,font,size,color)
    rect(0,0,S,S,white)
    c.setStrokeColor(BLUE);c.setLineWidth(1.5);c.rect(6,6,S-12,S-12,stroke=1,fill=0)
    rect(8,8,416,67,BLUE)
    rect(8,8,416,4,RED)
    txt(19,27,"INTERNATIONAL  /  POSTAL DISPATCH","Helvetica-Bold",9,white)
    fit(19,58,"X-TREME SUPER PRIORITY EXPRESS",393,"BarlowBold",34,white)
    rect(17,82,398,29,PALE)
    txt(25,103,"CLASS","BarlowBold",21,BLUE)
    txt(74,93,"0","BarlowBold",12,BLUE)
    txt(87,103,"MAIL","BarlowBold",21,BLUE)
    txt(289,101,"SERVICE  /  CLASS PRIME","Helvetica-Bold",8,BLUE)
    txt(19,128,"FROM","Helvetica-Bold",8,GRAY)
    txt(225,128,"TO","Helvetica-Bold",8,GRAY)
    line(213,119,213,177,HexColor("#b6c4d4"),.7)
    fit(19,146,"WORLD CAT MUSEUM",188,"BarlowBold",19)
    txt(19,160,"ZURICH, SWITZERLAND","Helvetica-Bold",10)
    fit(225,146,"MICHELE SPEELMAN",188,"BarlowBold",19)
    txt(225,160,"NORTH LINDEN, OH","Helvetica-Bold",10)
    line(18,177,414,177,BLUE,1.5)
    txt(19,191,"TRACKING NUMBER","Helvetica-Bold",8,GRAY)
    fit(19,218,code,395,"Courier-Bold",24,BLACK)
    line(18,230,414,230,BLUE,1)
    txt(19,248,"DISPATCH DATE","Helvetica-Bold",8,GRAY)
    txt(19,269,"24 DEC 2026","BarlowBold",20,BLUE)
    txt(19,294,"ROUTING","Helvetica-Bold",8,GRAY)
    txt(19,315,"CH / US","BarlowBold",20,BLUE)
    txt(19,340,"HANDLING","Helvetica-Bold",8,GRAY)
    txt(19,359,"CASE MATERIAL","BarlowBold",17,BLUE)
    # Vector QR with a four-module white quiet zone.
    q=qrencoder.QRCode(None,qrencoder.QRErrorCorrectLevel.M);q.addData(url);q.make()
    m=q.modules;n=len(m);side=135;unit=side/(n+8);left=274;top=236
    rect(left,top,side,side,white)
    for r,row in enumerate(m):
        for col,dark in enumerate(row):
            if dark:rect(left+(col+4)*unit,top+(r+4)*unit,unit+.015,unit+.015,BLACK)
    txt(299,378,"SCAN TO TRACK","Helvetica-Bold",8,BLUE)
    line(18,388,414,388,BLUE,1)
    txt(19,403,"WORLD CAT MUSEUM  /  OFFICE OF SPECIAL INVESTIGATIONS","Helvetica-Bold",8,BLUE)
    txt(19,419,"FICTIONAL TRACKING  •  NO POSTAGE VALUE","Helvetica-Bold",7,GRAY)
    c.restoreState()

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--base-url",default="https://nmlinks.us/Tracking/")
    p.add_argument("--tracking",default="HOHOHO20261225")
    p.add_argument("--out",default=str(ROOT/"output"))
    args=p.parse_args()
    code=args.tracking.strip().upper()
    if not re.fullmatch(r"[A-Z0-9-]{4,32}",code):p.error("Tracking must be 4–32 letters, digits or hyphens.")
    url=tracking_url(args.base_url,code)
    out=Path(args.out);out.mkdir(parents=True,exist_ok=True)
    c=canvas.Canvas(str(out/"Super-Priority-Express-6x6.pdf"),pagesize=(432,432))
    c.setTitle("Super Priority Express — 6 x 6 inch sticker")
    label(c,0,0,url,code);c.showPage();c.save()
    c=canvas.Canvas(str(out/"Super-Priority-Express-Letter.pdf"),pagesize=letter)
    w,h=letter;x=(w-432)/2;y=(h-432)/2
    label(c,x,y,url,code)
    c.setStrokeColor(GRAY);c.setLineWidth(.5)
    for xx in (x,x+432):
        for yy in (y,y+432):
            dx=-1 if xx==x else 1;dy=-1 if yy==y else 1
            c.line(xx+dx*3,yy,xx+dx*13,yy)
            c.line(xx,yy+dy*3,xx,yy+dy*13)
    c.showPage();c.save()
    # Make a matching deployable page when changing the code.
    html=(ROOT/"index.html").read_text()
    html=re.sub(r'const code="[^"]*";',lambda _: "const code="+json.dumps(code)+";",html,count=1)
    (out/"index.html").write_text(html)
    try:
        import fitz
        with fitz.open(out/"Super-Priority-Express-6x6.pdf") as doc:
            doc[0].get_pixmap(matrix=fitz.Matrix(300/72,300/72),alpha=False).save(out/"Super-Priority-Express-6x6.png")
    except ImportError:pass
    print("QR destination:",url)
    print("Files:",out.resolve())

if __name__=="__main__":main()
