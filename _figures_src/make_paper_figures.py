# Overview figures for two publication pages (TikZ, Century Gothic look).
# Compile with XeLaTeX (TeX Gyre Adventor + mathastext), like make_figures.py.
#
#   spic2026-overview  Markerless emotion recognition (SPIC 2026). Uses REAL data
#                      from github.com/michaelneri/emotion-recognition-human-movements:
#                      joints of clip 08_F_H_46_A (frontal, happiness) and the 32x32
#                      skeleton images produced by the repo's build_dataset.py.
#                      Set EMO_REPO to a clone of that repository.
#   access2024-overview  VR guideline for OSH training (IEEE Access 2024).
import os, sys
import numpy as np

EMO_REPO = os.environ.get('EMO_REPO', '../../emotion-recognition-human-movements')
CLIP = '08_F_H_46_A.mp4'
FRAMES = [12, 48, 84]

C = dict(ink='15171C', muted='5A606B', faint='D3D0C7', surface='FFFFFF', accent='4E008E', warm='B5651D')
PRE = r"""\documentclass[border=6pt]{standalone}
\usepackage{amsmath,amssymb}\usepackage{fontspec}\setmainfont{TeX Gyre Adventor}\setsansfont{TeX Gyre Adventor}\usepackage[italic]{mathastext}
\usepackage{tikz}\usetikzlibrary{arrows.meta,calc,positioning,shapes.symbols}
""" + ''.join(r'\definecolor{%s}{HTML}{%s}' % kv + '\n' for kv in C.items())
ARR = r'-{Stealth[length=2.2mm]}'

# COCO-17 limbs + virtual head/trunk/pelvis, as in build_dataset.py
LIMBS = [(5, 7), (7, 9), (6, 8), (8, 10), (11, 13), (13, 15), (12, 14), (14, 16)]


def spic():
    sys.path.insert(0, EMO_REPO)
    from build_dataset import to_pixels, draw_skeleton
    import pandas as pd
    meta = pd.read_excel(os.path.join(EMO_REPO, 'data/HEROES_dataset.xlsx'))
    idx = int(np.where(meta.FileName == CLIP)[0][0])
    K = np.load(os.path.join(EMO_REPO, 'data/keypoints_blurred.npz'))['keypoints'][idx]

    s = [r'\begin{tikzpicture}[font=\small, every node/.style={text=ink}]']

    # 1) Video frames with detected joints (cards stacked back to front)
    W, H = 1.55, 2.25
    for k, f in enumerate(FRAMES):
        ox, oy = 0.0 + 0.22 * k, 0.55 - 0.22 * k
        s.append(r'\filldraw[fill=surface, draw=faint, rounded corners=2pt] (%.2f,%.2f) rectangle ++(%.2f,%.2f);' % (ox, oy, W, H))
        xy = K[f, :, :2].astype(float)
        lo, hi = xy.min(0), xy.max(0)
        sc = min((W - 0.35) / (hi[0] - lo[0]), (H - 0.3) / (hi[1] - lo[1]))
        P = lambda j: (ox + W / 2 + (xy[j, 0] - (lo[0] + hi[0]) / 2) * sc, oy + H / 2 - (xy[j, 1] - (lo[1] + hi[1]) / 2) * sc)
        head = np.mean([P(j) for j in range(5)], 0); trunk = np.mean([P(5), P(6)], 0); pelvis = np.mean([P(11), P(12)], 0)
        segs = [(head, trunk), (pelvis, trunk), (P(5), trunk), (P(6), trunk), (P(11), pelvis), (P(12), pelvis)] + [(P(a), P(b)) for a, b in LIMBS]
        for a, b in segs:
            s.append(r'\draw[ink, line width=0.6pt, line cap=round] (%.3f,%.3f) -- (%.3f,%.3f);' % (*a, *b))
        for j in range(5, 17):
            s.append(r'\fill[accent] (%.3f,%.3f) circle (0.045);' % P(j))
        s.append(r'\fill[ink!25!surface] (%.3f,%.3f) circle (0.13);' % tuple(head))  # blurred face
    s.append(r'\node[anchor=north, align=center] at (1.22,0.0) {video frames\\[-1pt]\footnotesize face blurred,\\[-2pt]\footnotesize 17 joints};')

    s.append(r'\draw[%s, muted, line width=0.7pt] (2.2,1.55) -- (3.45,1.55) node[midway, above, font=\footnotesize, text=muted, align=center] {normalise};' % ARR)

    # 2) 32x32 binary skeleton images (real output of build_dataset.py)
    px = 0.055
    for k, f in enumerate(FRAMES):
        img = draw_skeleton(to_pixels(K[f, :, :2], 32), 32)
        ox, oy = 3.6 + 0.22 * k, 0.7 - 0.22 * k
        s.append(r'\fill[ink] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % (ox, oy, 32 * px, 32 * px))
        for r, c in zip(*np.nonzero(img)):
            s.append(r'\fill[surface] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % (ox + c * px, oy + (31 - r) * px, px, px))
        s.append(r'\draw[faint] (%.3f,%.3f) rectangle ++(%.3f,%.3f);' % (ox, oy, 32 * px, 32 * px))
    s.append(r'\node[anchor=north, align=center] at (4.72,0.0) {skeleton images\\[-1pt]\footnotesize $32\times32$ pixels,\\[-2pt]\footnotesize $T=120$ frames};')

    s.append(r'\draw[%s, muted, line width=0.7pt] (6.0,1.55) -- (6.85,1.55);' % ARR)

    # 3) 3D CNN: three blocks + 1x1x1 conv, shrinking
    def cube(x, y, w, h, d, col):
        return [r'\filldraw[fill=%s!22!surface, draw=%s, line width=0.6pt] (%.2f,%.2f) rectangle ++(%.2f,%.2f);' % (col, col, x, y, w, h),
                r'\filldraw[fill=%s!40!surface, draw=%s, line width=0.6pt] (%.2f,%.2f) -- ++(%.2f,%.2f) -- ++(%.2f,0) -- ++(%.2f,%.2f) -- cycle;' % (col, col, x, y + h, d, d, w, -d, -d),
                r'\filldraw[fill=%s!55!surface, draw=%s, line width=0.6pt] (%.2f,%.2f) -- ++(%.2f,%.2f) -- ++(0,%.2f) -- ++(%.2f,%.2f) -- cycle;' % (col, col, x + w, y, d, d, h, -d, -d)]
    blocks = [(7.0, 0.55, 0.32, 2.0, 0.42, 'accent', '16'), (7.9, 0.8, 0.42, 1.5, 0.32, 'accent', '64'),
              (8.85, 1.05, 0.55, 1.0, 0.22, 'accent', '256'), (9.83, 1.3, 0.18, 0.5, 0.12, 'warm', '4')]
    for x, y, w, h, d, col, lab in blocks:
        s += cube(x, y, w, h, d, col)
        s.append(r'\node[anchor=north, font=\footnotesize, text=muted] at (%.2f,%.2f) {%s};' % (x + w / 2, y - 0.02, lab))
    for (x1, y1, w1, h1, d1, *_), (x2, y2, *_r) in zip(blocks, blocks[1:]):
        s.append(r'\draw[%s, muted, line width=0.6pt] (%.2f,1.55) -- (%.2f,1.55);' % (ARR, x1 + w1 + d1 + 0.04, x2 - 0.04))
    s.append(r'\node[anchor=north, align=center] at (8.55,0.0) {3D CNN\\[-1pt]\footnotesize conv, BN, ELU,\\[-2pt]\footnotesize max+avg pooling};')

    # 4) Four emotions, the clip's true label highlighted
    s.append(r'\draw[%s, muted, line width=0.7pt] (10.2,1.55) -- (10.75,1.55);' % ARR)
    for k, (lab, on) in enumerate([('interest', 0), ('happiness', 1), ('boredom', 0), ('disgust', 0)]):
        y = 2.4 - 0.55 * k
        if on:
            s.append(r'\fill[accent] (10.97,%.2f) circle (0.11);' % y)
            s.append(r'\node[anchor=west, text=accent, font=\small\bfseries] at (11.15,%.2f) {%s};' % (y, lab))
        else:
            s.append(r'\draw[faint, line width=0.8pt] (10.97,%.2f) circle (0.11);' % y)
            s.append(r'\node[anchor=west, text=muted] at (11.15,%.2f) {%s};' % (y, lab))
    s.append(r'\node[anchor=north] at (11.8,0.0) {emotion};')
    s.append(r'\end{tikzpicture}')
    return '\n'.join(s)


def access():
    s = [r'\begin{tikzpicture}[font=\small, every node/.style={text=ink}]']
    # Literature review: stacked documents
    for k in range(3):
        x, y = 0.0 + 0.16 * k, 1.35 - 0.16 * k
        s.append(r'\filldraw[fill=surface, draw=muted, line width=0.5pt] (%.2f,%.2f) -- ++(1.0,0) -- ++(0,1.05) -- ++(-0.25,0.25) -- ++(-0.75,0) -- cycle;' % (x, y))
    for k in range(4):
        s.append(r'\draw[faint, line width=1.2pt] (0.47,%.2f) -- ++(0.7,0);' % (2.15 - 0.2 * k))
    s.append(r'\node[anchor=north, align=center] at (0.82,0.95) {systematic\\[-1pt]review};')
    s.append(r'\node[anchor=north, font=\footnotesize, text=muted] at (0.82,0.28) {PRISMA};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (1.85,1.95) -- (2.45,1.95);' % ARR)

    # Guideline badge with a simple VR headset glyph
    s.append(r'\filldraw[fill=accent!12!surface, draw=accent, line width=0.7pt, rounded corners=6pt] (2.55,0.55) rectangle (4.75,3.35);')
    s.append(r'\filldraw[fill=ink, rounded corners=5pt] (3.05,2.25) rectangle (4.25,2.95);')
    s.append(r'\fill[surface] (3.65,2.25) ellipse (0.16 and 0.13);')
    s.append(r'\filldraw[fill=accent!35!surface, draw=none] (3.22,2.42) rectangle (3.55,2.8); \filldraw[fill=accent!35!surface, draw=none] (3.75,2.42) rectangle (4.08,2.8);')
    s.append(r'\draw[ink, line width=1.2pt] (3.05,2.6) -- (2.85,2.6); \draw[ink, line width=1.2pt] (4.25,2.6) -- (4.45,2.6);')
    s.append(r'\node[align=center] at (3.65,1.55) {\textbf{VR guideline}\\[1pt]\footnotesize 9 key elements\\[-2pt]\footnotesize 29 items};')
    s.append(r'\draw[%s, muted, line width=0.7pt] (4.85,1.95) -- (5.4,1.95);' % ARR)

    # Four phases as numbered cards (2x2), each with two aspects the paper highlights
    phases = [('Design', 'accent', ['target audience', 'learning objectives']),
              ('Development', 'accent', ['hardware, software', 'interaction and UI']),
              ('Implementation', 'warm', ['physical space', 'sessions, duration']),
              ('Validation', 'warm', ['control groups', 'human factors'])]
    x0, y0, w, h, gx, gy = 5.5, 0.2, 3.45, 1.45, 0.25, 0.3
    for k, (name, col, items) in enumerate(phases):
        x = x0 + (k % 2) * (w + gx); y = y0 + (1 - k // 2) * (h + gy)
        s.append(r'\filldraw[fill=%s!12!surface, draw=%s, line width=0.6pt, rounded corners=5pt] (%.2f,%.2f) rectangle ++(%.2f,%.2f);' % (col, col, x, y, w, h))
        s.append(r'\filldraw[fill=%s, draw=none] (%.2f,%.2f) circle (0.19) node[text=surface, font=\footnotesize\bfseries] {%d};' % (col, x + 0.35, y + h - 0.33, k + 1))
        s.append(r'\node[anchor=west, font=\small\bfseries, text=%s] at (%.2f,%.2f) {%s};' % (col, x + 0.62, y + h - 0.33, name))
        for j, it in enumerate(items):
            yy = y + h - 0.78 - 0.36 * j
            s.append(r'\fill[%s] (%.2f,%.2f) circle (0.045);' % (col, x + 0.35, yy))
            s.append(r'\node[anchor=west, font=\footnotesize, text=ink] at (%.2f,%.2f) {%s};' % (x + 0.5, yy, it))
    s.append(r'\draw[%s, muted, line width=0.6pt] (%.2f,%.2f) -- (%.2f,%.2f);' % (ARR, x0 + w + 0.02, y0 + 2 * h + gy - 0.33, x0 + w + gx - 0.02, y0 + 2 * h + gy - 0.33))
    s.append(r'\draw[%s, muted, line width=0.6pt] (%.2f,%.2f) -- (%.2f,%.2f);' % (ARR, x0 + w + 0.02, y0 + h - 0.33, x0 + w + gx - 0.02, y0 + h - 0.33))
    s.append(r'\node[anchor=north, font=\footnotesize, text=muted] at (%.2f,%.2f) {VR training for occupational safety and health (OSH)};' % (x0 + w + gx / 2, y0 - 0.08))
    s.append(r'\end{tikzpicture}')
    return '\n'.join(s)


if __name__ == '__main__':
    for name, fn in [('spic2026-overview', spic), ('access2024-overview', access)]:
        open(name + '.tex', 'w').write(PRE + r'\begin{document}' + '\n' + fn() + '\n' + r'\end{document}' + '\n')
