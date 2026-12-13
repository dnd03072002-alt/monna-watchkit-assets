import cairocffi as cairo, math, random, sys
OUT = sys.argv[1]
NAVY = (0.06, 0.11, 0.18)
BLUE = (0.12, 0.53, 0.90)
YEL = (1.0, 0.76, 0.03)

def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x+w-r, y+r, r, -math.pi/2, 0); c.arc(x+w-r, y+h-r, r, 0, math.pi/2)
    c.arc(x+r, y+h-r, r, math.pi/2, math.pi); c.arc(x+r, y+r, r, math.pi, 1.5*math.pi)
    c.close_path()

def bg(c, W, H, rain=True, seed=1):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.10, 0.17, 0.27); g.add_color_stop_rgb(1, *NAVY)
    c.set_source(g); c.paint()
    if rain:
        random.seed(seed); c.set_line_width(2); c.set_line_cap(cairo.LINE_CAP_ROUND)
        for _ in range(int(W*H/5000)):
            x, y = random.uniform(0, W), random.uniform(0, H); L = random.uniform(18, 40)
            c.set_source_rgba(0.7, 0.82, 1, random.uniform(0.08, 0.25))
            c.move_to(x, y); c.line_to(x-L*0.25, y+L); c.stroke()

def scene(c, x, y, w, h):
    g = cairo.LinearGradient(0, y, 0, y+h)
    g.add_color_stop_rgb(0, 0.45, 0.55, 0.65); g.add_color_stop_rgb(0.55, 0.30, 0.36, 0.43)
    g.add_color_stop_rgb(0.56, 0.16, 0.18, 0.21); g.add_color_stop_rgb(1, 0.10, 0.11, 0.13)
    c.set_source(g); c.rectangle(x, y, w, h); c.fill()
    hz = y+h*0.55; cx = x+w/2
    c.set_source_rgb(0.20, 0.22, 0.25)
    c.move_to(cx-w*0.06, hz); c.line_to(cx+w*0.06, hz); c.line_to(x+w*1.0, y+h); c.line_to(x, y+h); c.close_path(); c.fill()
    c.set_source_rgb(*YEL)
    for i in range(4):
        t0, t1 = 0.08+i*0.24, 0.18+i*0.24
        ya, yb = hz+(y+h-hz)*t0, hz+(y+h-hz)*t1
        wa, wb = 2+6*t0, 2+6*t1
        c.move_to(cx-wa, ya); c.line_to(cx+wa, ya); c.line_to(cx+wb, yb); c.line_to(cx-wb, yb); c.close_path(); c.fill()
    # car tail lights
    c.set_source_rgb(0.25, 0.27, 0.30); rrect(c, cx-w*0.07, hz-h*0.06, w*0.14, h*0.09, 6); c.fill()
    for dx in (-1, 1):
        c.set_source_rgba(1, 0.2, 0.2, 0.9); c.arc(cx+dx*w*0.05, hz-h*0.02, h*0.018, 0, 2*math.pi); c.fill()
    # trees
    c.set_source_rgb(0.18, 0.28, 0.24)
    for tx in (0.08, 0.18, 0.80, 0.91):
        bx = x+w*tx; c.move_to(bx, hz-h*0.30); c.line_to(bx+w*0.05, hz); c.line_to(bx-w*0.05, hz); c.close_path(); c.fill()

def fog(c, x, y, w, h, seed=3):
    c.set_source_rgba(0.88, 0.90, 0.93, 0.78); c.rectangle(x, y, w, h); c.fill()
    random.seed(seed)
    for _ in range(140):
        px, py, r = random.uniform(x, x+w), random.uniform(y, y+h), random.uniform(6, 30)
        rg = cairo.RadialGradient(px, py, 0, px, py, r)
        rg.add_color_stop_rgba(0, 1, 1, 1, 0.35); rg.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.set_source(rg); c.arc(px, py, r, 0, 2*math.pi); c.fill()
    for _ in range(18):  # drips
        px, py = random.uniform(x+10, x+w-10), random.uniform(y, y+h*0.6); L = random.uniform(20, 70)
        c.set_source_rgba(0.6, 0.66, 0.72, 0.5); c.set_line_width(3)
        c.move_to(px, py); c.line_to(px+random.uniform(-3, 3), py+L); c.stroke()
        c.arc(px, py+L, 4, 0, 2*math.pi); c.fill()

def gloss(c, x, y, w, h):
    c.set_source_rgba(1, 1, 1, 0.18)
    c.move_to(x+w*0.08, y); c.line_to(x+w*0.30, y); c.line_to(x+w*0.12, y+h); c.line_to(x-w*0.10, y+h); c.close_path(); c.fill()

def helmet(c, cx, cy, s, mode):
    # shell
    g = cairo.LinearGradient(cx-0.5*s, 0, cx+0.5*s, 0)
    g.add_color_stop_rgb(0, 0.30, 0.32, 0.35); g.add_color_stop_rgb(0.45, 0.55, 0.57, 0.60); g.add_color_stop_rgb(1, 0.22, 0.24, 0.27)
    c.save(); c.translate(cx, cy-0.05*s); c.scale(0.5*s, 0.52*s); c.arc(0, 0, 1, 0, 2*math.pi); c.restore()
    c.set_source(g); c.fill()
    c.set_source(g); rrect(c, cx-0.40*s, cy+0.15*s, 0.80*s, 0.36*s, 0.16*s); c.fill()
    c.set_source_rgb(0.12, 0.13, 0.15); rrect(c, cx-0.13*s, cy+0.36*s, 0.26*s, 0.08*s, 0.03*s); c.fill()  # chin vent
    # visor
    vx, vy, vw, vh = cx-0.42*s, cy-0.16*s, 0.84*s, 0.40*s
    c.save(); rrect(c, vx, vy, vw, vh, 0.14*s); c.clip()
    scene(c, vx, vy, vw, vh)
    if mode == 'fog':
        fog(c, vx, vy, vw, vh)
    elif mode == 'split':
        c.save(); c.rectangle(vx, vy, vw/2, vh); c.clip(); fog(c, vx, vy, vw, vh); c.restore()
        c.set_source_rgba(1, 1, 1, 0.9); c.set_line_width(4); c.set_dash([10, 8])
        c.move_to(cx, vy); c.line_to(cx, vy+vh); c.stroke(); c.set_dash([])
    if mode in ('clear', 'split'):
        fx = cx if mode == 'split' else vx+0.07*s
        c.set_source_rgba(0.45, 0.75, 1, 0.9); c.set_line_width(3); c.set_dash([8, 6])
        rrect(c, fx+6, vy+0.05*s, vx+vw-0.07*s-fx-6, vh-0.10*s, 0.09*s); c.stroke(); c.set_dash([])
    gloss(c, vx+vw*0.55, vy, vw*0.4, vh)
    c.restore()
    c.set_source_rgb(0.10, 0.11, 0.13); c.set_line_width(0.025*s); rrect(c, vx, vy, vw, vh, 0.14*s); c.stroke()
    for dx in (-1, 1):  # pivots
        c.set_source_rgb(0.15, 0.16, 0.18); c.arc(cx+dx*0.44*s, cy+0.04*s, 0.035*s, 0, 2*math.pi); c.fill()

def surf(W, H):
    S = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); return S, cairo.Context(S)

S, c = surf(1080, 940); bg(c, 1080, 940, seed=7); helmet(c, 540, 470, 760, 'split'); S.write_to_png(f'{OUT}/hero.png')
S, c = surf(600, 560); bg(c, 600, 560, seed=2); helmet(c, 300, 285, 470, 'fog'); S.write_to_png(f'{OUT}/before.png')
S, c = surf(600, 560); bg(c, 600, 560, seed=2); helmet(c, 300, 285, 470, 'clear'); S.write_to_png(f'{OUT}/after.png')

# steps
def step_bg(c, W, H):
    c.set_source_rgb(0.93, 0.95, 0.98); c.paint()
def visor_shape(c, x, y, w, h):
    c.move_to(x, y+h*0.25); c.curve_to(x+w*0.25, y-h*0.05, x+w*0.75, y-h*0.05, x+w, y+h*0.25)
    c.line_to(x+w*0.94, y+h); c.curve_to(x+w*0.70, y+h*0.85, x+w*0.30, y+h*0.85, x+w*0.06, y+h); c.close_path()
W, H = 600, 450
# 1 wipe
S, c = surf(W, H); step_bg(c, W, H)
visor_shape(c, 60, 110, 480, 230); c.set_source_rgba(0.75, 0.85, 0.95, 0.6); c.fill_preserve(); c.set_source_rgb(0.35, 0.45, 0.55); c.set_line_width(4); c.stroke()
c.save(); c.translate(330, 215); c.rotate(-0.25); c.set_source_rgb(*YEL); rrect(c, -80, -55, 160, 110, 18); c.fill()
c.set_source_rgba(0, 0, 0, 0.15); c.set_line_width(3)
for i in range(-60, 70, 20): c.move_to(i, -55); c.line_to(i+20, 55); c.stroke()
c.restore()
c.set_source_rgb(*BLUE); c.set_line_width(6); c.set_line_cap(cairo.LINE_CAP_ROUND)
c.arc(200, 225, 70, 2.4, 4.3); c.stroke(); c.arc(460, 225, 70, -0.9, 0.9); c.stroke()
for (sx, sy) in ((150, 170), (480, 290), (420, 140)):
    c.set_source_rgb(1, 1, 1); c.move_to(sx, sy-14); c.line_to(sx+4, sy-4); c.line_to(sx+14, sy); c.line_to(sx+4, sy+4)
    c.line_to(sx, sy+14); c.line_to(sx-4, sy+4); c.line_to(sx-14, sy); c.line_to(sx-4, sy-4); c.close_path(); c.fill()
S.write_to_png(f'{OUT}/step1.png')
# 2 peel
S, c = surf(W, H); step_bg(c, W, H)
c.set_source_rgba(0.85, 0.92, 1, 1); rrect(c, 110, 120, 380, 210, 70); c.fill()
c.save(); rrect(c, 110, 120, 380, 210, 70); c.clip()
c.set_source_rgb(*BLUE); c.move_to(110, 120); c.line_to(400, 120); c.line_to(250, 330); c.line_to(110, 330); c.close_path(); c.fill(); c.restore()
c.set_source_rgb(0.30, 0.62, 0.95); c.move_to(400, 120); c.curve_to(470, 150, 470, 230, 430, 300); c.line_to(250, 330); c.close_path(); c.fill()
c.set_source_rgba(0, 0, 0, 0.12); c.move_to(400, 120); c.line_to(250, 330); c.set_line_width(4); c.stroke()
c.set_source_rgb(*YEL); c.set_line_width(7); c.move_to(470, 330); c.curve_to(520, 300, 530, 240, 505, 190); c.stroke()
c.move_to(505, 190); c.line_to(488, 215); c.move_to(505, 190); c.line_to(530, 208); c.stroke()
S.write_to_png(f'{OUT}/step2.png')
# 3 apply & press
S, c = surf(W, H); step_bg(c, W, H)
visor_shape(c, 60, 110, 480, 230); c.set_source_rgba(0.75, 0.85, 0.95, 0.6); c.fill_preserve(); c.set_source_rgb(0.35, 0.45, 0.55); c.set_line_width(4); c.stroke()
c.set_source_rgba(0.55, 0.80, 1, 0.55); rrect(c, 150, 150, 300, 150, 55); c.fill()
c.set_source_rgb(*BLUE); c.set_line_width(4); c.set_dash([10, 7]); rrect(c, 150, 150, 300, 150, 55); c.stroke(); c.set_dash([])
c.set_source_rgb(*YEL); c.set_line_width(6)
for ang in (0, math.pi):
    for k in (1,):
        x0 = 300 + math.cos(ang)*30; x1 = 300 + math.cos(ang)*130
        c.move_to(x0, 225); c.line_to(x1, 225); c.stroke()
        c.move_to(x1, 225); c.line_to(x1-math.cos(ang)*18, 210); c.move_to(x1, 225); c.line_to(x1-math.cos(ang)*18, 240); c.stroke()
c.set_source_rgb(1, 1, 1); c.arc(300, 225, 22, 0, 2*math.pi); c.fill(); c.set_source_rgb(*BLUE); c.arc(300, 225, 22, 0, 2*math.pi); c.stroke()
S.write_to_png(f'{OUT}/step3.png')
print('done')
