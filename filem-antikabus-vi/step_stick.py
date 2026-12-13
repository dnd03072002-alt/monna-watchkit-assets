import cairocffi as cairo, math, sys
sys.argv=['x','out']
exec(open('draw.py').read().split("S, c = surf(1080, 940)")[0])
def visor_shape(c, x, y, w, h):
    c.move_to(x, y+h*0.25); c.curve_to(x+w*0.25, y-h*0.05, x+w*0.75, y-h*0.05, x+w, y+h*0.25)
    c.line_to(x+w*0.94, y+h); c.curve_to(x+w*0.70, y+h*0.85, x+w*0.30, y+h*0.85, x+w*0.06, y+h); c.close_path()
S = cairo.ImageSurface(cairo.FORMAT_RGB24, 600, 450); c = cairo.Context(S)
c.set_source_rgb(0.93,0.95,0.98); c.paint()
visor_shape(c, 60, 170, 480, 230); c.set_source_rgba(0.75,0.85,0.95,0.6); c.fill_preserve(); c.set_source_rgb(0.35,0.45,0.55); c.set_line_width(4); c.stroke()
# film (blue protective face) hovering above, with white backing liner peeling
c.set_source_rgb(*BLUE); rrect(c, 160, 40, 280, 120, 45); c.fill()
c.set_source_rgb(1,1,1); c.move_to(380, 160); c.curve_to(430, 175, 470, 150, 480, 110); c.line_to(440, 52); c.curve_to(445, 110, 420, 150, 380, 160); c.close_path(); c.fill()
c.set_source_rgba(0,0,0,0.25); c.set_line_width(2); c.stroke()
c.set_source_rgb(*YEL); c.set_line_width(7); c.set_line_cap(cairo.LINE_CAP_ROUND)
c.move_to(300, 175); c.line_to(300, 245); c.stroke()
c.move_to(282, 225); c.line_to(300, 247); c.line_to(318, 225); c.stroke()
S.write_to_png('out/step_stick.png')
from PIL import Image; Image.open('out/step_stick.png').convert('RGB').save('out/step_stick.jpg', quality=86)
