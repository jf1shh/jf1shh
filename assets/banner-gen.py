import random, math, re, sys, subprocess
def make(name,W,H,sx,sy,sw,sh,scale=1.0,tag=True,url=True,mark=True,sub=None,title="Jared Fisher",label="AI agent builder"):
    random.seed(7)
    # content block in safe area (sx,sy,sw,sh); text left-aligned at sx+pad
    f=scale
    tx=sx+int(40*f); ty=sy+int(sh*0.18)
    nodes=[(random.uniform(0,W),random.uniform(0,H)) for _ in range(int(46*W*H/(1584*396)**1*0.9)+20)]
    # text bbox approx
    tw=int(760*f); th=int(250*f)
    urly0 = sy+sh-int(30*f)
    def inside(x,y): return (tx-20<x<tx+tw and ty-20<y<ty+th) or (tx-20<x<tx+int(640*f) and urly0-int(50*f)<y<urly0+int(10*f)) or (url and sx+sw-int(400*f)<x<sx+sw and urly0-int(90*f)<y<urly0+int(20*f))
    els=[]
    for i,(x,y) in enumerate(nodes):
        ds=sorted(((math.hypot(x-a,y-b),j) for j,(a,b) in enumerate(nodes) if j!=i))[:2]
        for d,j in ds:
            if j>i and d<230*f:
                a,b=nodes[j]
                if any(inside(x+(a-x)*t/10,y+(b-y)*t/10) for t in range(11)): continue
                els.append(f'<line x1="{x:.0f}" y1="{y:.0f}" x2="{a:.0f}" y2="{b:.0f}" stroke="#A78BFA" stroke-opacity="{max(.06,.32-d/(900*f)):.2f}" stroke-width="{f:.1f}"/>')
    for x,y in nodes:
        if inside(x,y): continue
        els.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{random.choice([1.5,2,2.5,3.5])*f:.1f}" fill="{random.choice(["#C4B5FD","#7C3AED","#C4B5FD","#0EA5E9"])}" fill-opacity="{random.uniform(.5,1):.2f}"/>')
    urlx = sx+sw-int(40*f); urly = sy+sh-int(30*f)
    html=f'''<!doctype html><html><head><style>
@font-face{{font-family:Inter;src:url(inter-var-latin.woff2) format("woff2");font-weight:100 900}}
@font-face{{font-family:JBM;src:url(jetbrains-mono-var-latin.woff2) format("woff2");font-weight:100 800}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden;background:#0D0B14}}
.wrap{{position:relative;width:{W}px;height:{H}px;
background:radial-gradient({int(900*f)}px {int(420*f)}px at {sx+int(sw*0.78)}px {sy+int(sh*0.2)}px,rgba(124,58,237,.38),transparent 65%),
radial-gradient({int(500*f)}px {int(300*f)}px at {sx+sw}px {sy+sh}px,rgba(14,165,233,.10),transparent 70%),
radial-gradient({int(700*f)}px {int(380*f)}px at {sx+int(sw*.2)}px {sy+sh}px,rgba(30,27,75,.9),transparent 70%),#0D0B14}}
svg{{position:absolute;inset:0}}
.grid{{position:absolute;inset:0;background-image:linear-gradient(rgba(196,181,253,.045) 1px,transparent 1px),linear-gradient(90deg,rgba(196,181,253,.045) 1px,transparent 1px);background-size:{int(44*f)}px {int(44*f)}px}}
.txt{{position:absolute;left:{tx}px;top:{ty}px;font-family:Inter;color:#F4F2FA}}
.lbl{{font-family:JBM;font-size:{17*f:.0f}px;letter-spacing:.14em;color:#C4B5FD;text-transform:uppercase}}
.lbl b{{color:#7C3AED;font-weight:700}}
h1{{margin:{14*f:.0f}px 0 0;font-size:{84*f:.0f}px;font-weight:800;letter-spacing:-.035em;line-height:1}}
h1 span{{background:linear-gradient(90deg,#F4F2FA 0%,#C4B5FD 55%,#7C3AED 100%);-webkit-background-clip:text;color:transparent}}
.tag{{margin-top:{18*f:.0f}px;font-size:{25*f:.0f}px;font-weight:500;color:rgba(244,242,250,.86)}}
.tag i{{font-style:normal;color:#7C3AED;padding:0 {10*f:.0f}px}}
.url{{position:absolute;right:{W-urlx}px;bottom:{H-urly}px;font-family:JBM;font-size:{24*f:.0f}px;font-weight:600;color:#F4F2FA;
padding:{10*f:.0f}px {18*f:.0f}px;border:{max(1,f):.0f}px solid rgba(124,58,237,.7);border-radius:{10*f:.0f}px;background:rgba(13,11,20,.72);box-shadow:0 0 {28*f:.0f}px rgba(124,58,237,.45)}}
.url::before{{content:"> ";color:#7C3AED}}
.mark{{position:absolute;left:{tx}px;bottom:{H-urly+int(8*f)}px;font-family:JBM;font-size:{16*f:.0f}px;color:rgba(196,181,253,.7);letter-spacing:.06em}}
</style></head><body><div class="wrap"><div class="grid"></div><svg width="{W}" height="{H}">{"".join(els)}</svg>
<div class="txt"><div class="lbl"><b>//</b> {label}</div><h1><span>{title}</span></h1>
{f'<div class="tag">{sub}</div>' if sub else ('<div class="tag">Claims AI<i>·</i>Developer tools<i>·</i>Games<i>·</i>17 years in claims</div>' if tag else '')}</div>
{'<div class="mark">jf1shh · Unreal modding as urPackage since 2009</div>' if mark else ''}
{'<div class="url">jaredfisher.dev</div>' if url else ''}</div></body></html>'''
    open(f'/tmp/bset/{name}.html','w').write(html)
    subprocess.run(['google-chrome','--headless=new','--no-sandbox','--disable-gpu','--hide-scrollbars','--force-device-scale-factor=1',f'--window-size={W},{H}','--virtual-time-budget=3000',f'--screenshot=/tmp/bset/{name}.png',f'file:///tmp/bset/{name}.html'],capture_output=True)
# YouTube: 2560x1440, safe 1546x423 centered (507,508)
make('youtube',2560,1440,507,508,1546,423,scale=1.0)
# X header 1500x500; avatar covers bottom-left ~ (0..~300, 330..500)
make('x-header',1500,500,300,40,1180,420,scale=1.05)
# OG card 1200x630
make('og-card',1200,630,40,60,1120,520,scale=1.15)
make('gh-portfolio',1280,640,40,60,1200,530,scale=1.2)
make('gh-claims-rag',1280,640,40,60,1200,530,scale=1.2,title="ClaimsRAG",label="Jared Fisher · claims AI",sub="Cited, refusal-first RAG for auto claims")
make('gh-harness',1280,640,40,60,1200,530,scale=1.05,title="Agentic App Harness",label="Jared Fisher · developer tools",sub="Spec-driven framework<i>·</i>six live demos<i>·</i>CI gates")
