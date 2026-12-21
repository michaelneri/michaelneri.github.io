# Home page figures (TikZ). Compile with XeLaTeX: needs the TeX Gyre Adventor
# font (a free Century Gothic look-alike) and the mathastext package.
import math, random
random.seed(7)
TH = {
 'light': dict(ink='15171C', muted='5A606B', faint='D3D0C7', surface='F7F6F9', accent='4E008E', warm='B5651D'),
 'dark':  dict(ink='ECEDEF', muted='A3A8B2', faint='3A3F48', surface='111317', accent='C4A3F2', warm='F0A35E'),
}
PRE = r"""\documentclass[border=4pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{fontspec}\setmainfont{TeX Gyre Adventor}\setsansfont{TeX Gyre Adventor}\usepackage[italic]{mathastext}
\usepackage{tikz}\usepackage{pgfplots}\pgfplotsset{compat=1.17}
\usetikzlibrary{arrows.meta,calc,decorations.pathreplacing,positioning}
"""
def colors(t):
    return ''.join(r'\definecolor{%s}{HTML}{%s}'%(k,v)+'\n' for k,v in TH[t].items())
ARR = r'-{Stealth[length=2.2mm]}'

def fig1():
    s = [r'\begin{tikzpicture}[font=\small, every node/.style={text=ink}]',
         r'\useasboundingbox (-0.3,-0.15) rectangle (12.2,5.35);']
    # talker
    s.append(r'\fill[accent!22!surface, draw=accent, line width=0.6pt] plot[domain=0:360, samples=120, smooth cycle] ({0.75+0.85*(1+0.6*cos(\x))/1.6*cos(\x)},{3.95+0.85*(1+0.6*cos(\x))/1.6*sin(\x)});')
    s.append(r'\fill[ink] (0.75,3.95) circle (0.17);')
    s.append(r'\node[anchor=north] at (0.75,3.3) {human talker};')
    # loudspeaker
    s.append(r'\fill[warm!25!surface, draw=warm, line width=0.6pt] plot[domain=-90:90, samples=120, smooth] ({0.75+1.05*(cos(\x))^8*cos(\x)},{1.4+1.05*(cos(\x))^8*sin(\x)}) -- cycle;')
    s.append(r'\fill[ink] (0.55,1.25) rectangle (0.7,1.55); \fill[ink] (0.7,1.25) -- (0.86,1.12) -- (0.86,1.68) -- (0.7,1.55) -- cycle;')
    s.append(r'\node[anchor=north] at (0.75,0.95) {replay device};')
    # array
    s.append(r'\draw[muted, dashed] (3.75,2.7) circle (0.48);')
    for a in (45,135,225,315):
        s.append(r'\fill[ink] ($(3.75,2.7)+(%d:0.48)$) circle (0.075);'%a)
    s.append(r'\node[anchor=north, align=center] at (3.75,2.1) {mic array};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (2.0,3.95) to[out=0,in=150] (3.2,3.0);'%ARR)
    s.append(r'\draw[%s, muted, line width=0.7pt] (2.0,1.4) to[out=0,in=210] (3.2,2.4);'%ARR)
    # maps
    def amap(x0,y0,w,h,az,el,sig,col):
        nx,ny=14,8; out=[]
        for i in range(nx):
            for j in range(ny):
                a=-180+ (i+0.5)*360/nx; e=-90+(j+0.5)*180/ny
                v=math.exp(-(((a-az)/sig[0])**2+((e-el)/sig[1])**2)/2)
                v+=0.18*math.exp(-(((a-az+150)/40)**2+((e+20)/30)**2)/2)
                pct=int(min(1,v)*100)
                out.append(r'\fill[%s!%d!surface] (%.3f,%.3f) rectangle (%.3f,%.3f);'%(col,pct,x0+i*w/nx,y0+j*h/ny,x0+(i+1)*w/nx-0.012,y0+(j+1)*h/ny-0.012))
        out.append(r'\draw[faint] (%.2f,%.2f) rectangle (%.2f,%.2f);'%(x0,y0,x0+w,y0+h))
        return out
    s += amap(5.1,3.05,2.8,1.6,20,10,(70,45),'accent')
    s += amap(5.1,0.75,2.8,1.6,20,10,(28,18),'warm')
    s.append(r'\node[anchor=south] at (6.5,4.68) {acoustic maps};')
    s.append(r'\node[anchor=north] at (6.5,0.72) {azimuth $\theta$ $\times$ elevation $\phi$};')
    
    s.append(r'\draw[%s, muted, line width=0.7pt] (4.3,2.95) -- (5.05,3.6);'%ARR)
    s.append(r'\draw[%s, muted, line width=0.7pt] (4.3,2.45) -- (5.05,1.8);'%ARR)
    # CNN
    for k,(h,x) in enumerate([(2.0,8.55),(1.55,8.9),(1.1,9.25),(0.65,9.6)]):
        s.append(r'\filldraw[fill=surface, draw=ink, line width=0.6pt] (%.2f,%.2f) rectangle ++(0.24,%.2f);'%(x,2.7-h/2,h))
    s.append(r'\draw[%s, muted, line width=0.7pt] (7.95,3.85) -- (8.5,3.2);'%ARR)
    s.append(r'\draw[%s, muted, line width=0.7pt] (7.95,1.55) -- (8.5,2.2);'%ARR)
    s.append(r'\node[anchor=north, align=center] at (9.2,1.65) {CNN\\[-1pt]\footnotesize $\approx$6k params};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (9.9,2.85) -- (10.45,3.45);'%ARR)
    s.append(r'\draw[%s, muted, line width=0.7pt] (9.9,2.55) -- (10.45,1.95);'%ARR)
    s.append(r'\node[anchor=west, text=accent, font=\small\bfseries] at (10.5,3.5) {genuine};')
    s.append(r'\node[anchor=west, text=warm, font=\small\bfseries] at (10.5,1.9) {replay};')
    s.append(r'\end{tikzpicture}')
    return '\n'.join(s)

def fig2():
    t0=6.0; tmix=40.0
    early=[(10.5,.58),(13.2,-.5),(16.4,.46),(19.1,-.42),(22.7,.38),(25.8,-.33),(29.4,.31),(33.0,-.27),(36.6,.24)]
    late=[]; t=tmix+0.3
    while t<120:
        late.append((t, random.gauss(0,1)*0.13*math.exp(-(t-tmix)/26)))
        t+=0.35
    tab=lambda pts: ' '.join('(%.2f,%.4f)'%p for p in pts)
    return r"""\begin{tikzpicture}[font=\small]
\begin{axis}[width=12.6cm, height=5.6cm, scale only axis=false, xmin=0, xmax=120, ymin=-0.62, ymax=1.18,
 axis lines=left, axis line style={muted, -{Stealth[length=2mm]}}, ytick=\empty, xtick={20,40,60,80,100},
 tick style={muted}, ticklabel style={text=muted, font=\footnotesize}, xlabel={time $t$ (ms)}, ylabel={$h(t)$},
 label style={text=ink}, clip=false, every axis x label/.style={at={(axis description cs:0.93,-0.13)},anchor=north, text=ink}]
\fill[accent!13!surface] (axis cs:%(t1)s,-0.62) rectangle (axis cs:%(tmix)s,1.05);
\fill[warm!13!surface] (axis cs:%(tmix)s,-0.62) rectangle (axis cs:120,1.05);
\draw[muted, dashed] (axis cs:%(tmix)s,-0.62) -- (axis cs:%(tmix)s,1.12) node[anchor=south, text=ink]{$t_{\mathrm{mix}}$};
\addplot[ycomb, warm, line width=0.5pt] coordinates {%(late)s};
\addplot[ycomb, accent, line width=1.1pt, mark=*, mark size=1pt] coordinates {%(early)s};
\addplot[ycomb, ink, line width=1.5pt, mark=*, mark size=1.4pt] coordinates {(%(t0)s,1.0)};
\node[anchor=west, text=ink, align=left] at (axis cs:%(t0l)s,0.98) {direct path};
\node[text=accent, font=\small\bfseries] at (axis cs:23.5,0.78) {early reflections};
\node[text=warm, font=\small\bfseries] at (axis cs:80,0.78) {late reverberation};
\draw[decorate, decoration={brace, mirror, amplitude=4pt}, ink] (axis cs:0,-0.7) -- (axis cs:%(t0)s,-0.7) node[midway, below=5pt, text=ink] {$\tau$};
\node[anchor=north west, draw=faint, fill=surface, rounded corners=2pt, inner sep=4pt, text=ink] at (axis cs:62,0.55) {$\hat d = c\,\tau$ \ (time-calibrated)};
\end{axis}
\end{tikzpicture}"""%dict(t0=t0,tmix=tmix,t1=t0+2.2,t0l=t0+2.0,early=tab(early),late=tab(late))

def fig3():
    s=[r'\begin{tikzpicture}[font=\small, every node/.style={text=ink}]', r'\useasboundingbox (-0.2,-0.15) rectangle (12.3,5.35);']
    cols=['accent','warm','accent!55!surface','warm!55!surface','muted','accent!75!warm']
    cx,cy,R=1.75,2.85,1.45
    pts=[]
    for _ in range(900):
        u=random.uniform(-1,1); ph=random.uniform(0,2*math.pi)
        r=R*(1+0.12*math.sin(3*ph)+0.1*u)
        x=r*math.sqrt(1-u*u)*math.cos(ph); y=r*u*0.85; z=r*math.sqrt(1-u*u)*math.sin(ph)
        if z< -0.2*R: continue
        patch=(int((ph%(2*math.pi))/(2*math.pi)*3)+ (3 if u>0.1 else 0))%6
        pts.append((z,x,y,patch))
    pts.sort()
    for z,x,y,p in pts:
        s.append(r'\fill[%s] (%.3f,%.3f) circle (%.3f);'%(cols[p],cx+x,cy+y,0.028+0.012*(z/R+0.2)))
    s.append(r'\node[anchor=north, align=center] at (1.75,1.2) {distorted point cloud\\[-1pt]\footnotesize no reference needed};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (3.45,2.85) -- (4.05,2.85);'%ARR)
    # patches
    for k,(yy,c,lab) in enumerate([(4.15,'accent',r'$p_1$'),(2.95,'warm',r'$p_2$'),(1.25,'accent!55!surface',r'$p_N$')]):
        for _ in range(28):
            a=random.uniform(0,2*math.pi); rr=0.32*math.sqrt(random.random())
            s.append(r'\fill[%s] (%.3f,%.3f) circle (0.035);'%(c,4.55+rr*math.cos(a),yy+rr*math.sin(a)*0.8))
        s.append(r'\node[anchor=west] at (4.92,%.2f) {%s};'%(yy,lab))
    s.append(r'\node at (4.6,2.15) {$\vdots$};')
    s.append(r'\node[anchor=south] at (4.6,4.55) {patches};')
    # features
    for k,yy in enumerate([4.15,2.95,1.25]):
        s.append(r'\draw[%s, muted, line width=0.6pt] (5.45,%.2f) -- (5.95,%.2f);'%(ARR,yy,yy))
        hs=[random.uniform(0.15,0.5) for _ in range(6)]
        for j,h in enumerate(hs):
            c='accent' if j<3 else 'warm'
            s.append(r'\fill[%s] (%.3f,%.3f) rectangle ++(0.13,%.3f);'%(c,6.1+j*0.18+(0.08 if j>=3 else 0),yy-0.25,h))
    s.append(r'\node[anchor=south, align=center] at (6.7,4.55) {\textcolor{accent}{structure}\\[-2pt]+ \textcolor{warm}{texture}};')
    # pooling
    s.append(r'\draw[fill=surface, draw=ink, line width=0.7pt] (8.95,2.85) circle (0.42) node {$\Sigma$};')
    for yy,lab,ang in [(4.15,'$w_1$',150),(2.95,'$w_2$',180),(1.25,'$w_N$',210)]:
        s.append(r'\draw[%s, muted, line width=0.6pt] (7.4,%.2f) -- ($(8.95,2.85)+(%d:0.46)$) node[pos=0.4, above, font=\footnotesize, text=muted]{%s};'%(ARR,yy,ang,lab))
    s.append(r'\node[anchor=north, align=center] at (9.0,2.3) {weighted\\[-1pt]pooling};')
    s.append(r'\node[anchor=north, font=\footnotesize, text=muted] at (8.95,1.1) {$\hat q=\sum_i w_i\, g(\mathbf{s}_i,\mathbf{t}_i)$};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (9.45,2.85) -- (10.05,2.85);'%ARR)
    # gauge
    gx,gy=11.2,2.55
    for k in range(5):
        a0=180-k*36; a1=a0-36
        s.append(r'\draw[line width=4pt, %s] ($(%.2f,%.2f)+(%d:0.85)$) arc (%d:%d:0.85);'%(['warm','warm!60!surface','muted!50!surface','accent!60!surface','accent'][k],gx,gy,a0,a0,a1+2))
    s.append(r'\draw[ink, line width=1.2pt, -{Stealth[length=2mm]}] (%.2f,%.2f) -- ++(52:0.7);'%(gx,gy))
    s.append(r'\fill[ink] (%.2f,%.2f) circle (0.07);'%(gx,gy))
    s.append(r'\node[anchor=north, align=center] at (%.2f,%.2f) {predicted\\[-1pt]MOS};'%(gx,gy-0.15))
    s.append(r'\end{tikzpicture}')
    return '\n'.join(s)

for name,fn in [('replay',fig1),('distance',fig2),('pcqa',fig3)]:
    body=fn()
    for t in TH:
        open(f'{name}-{t}.tex','w').write(PRE+colors(t)+r'\begin{document}'+'\n'+body+'\n'+r'\end{document}'+'\n')
