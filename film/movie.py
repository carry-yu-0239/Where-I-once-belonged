# 原住址 / Where I once belonged. Drawing coordinates 1280 x 720.
import os, sys, math, random, functools, subprocess, time
from pathlib import Path

root = Path(__file__).resolve().parent.parent
os.chdir(root)
sys.path.insert(0, str(root / "work/libs"))
import numpy as np
from PIL import Image, ImageFont, ImageDraw
from math import sin, cos, pi, atan2, hypot, sqrt, exp, log
import cairo as cr, moderngl as gl

cache = functools.lru_cache(None)


def clamp(a):
    return min(1, max(0, a))


def s(a, b, x=None):
    v = clamp(((t if x is None else x) - a) / (b - a))
    return v * v * (3 - 2 * v)


def bell(a, w):
    return exp(-(((t - a) / w) ** 2))


def mix(a, b, u):
    return a + (b - a) * u


def rnd(i):
    return (sin(i * 157.113 + 19.117) * 8638.451) % 1


def rng(i):
    return random.Random(i).uniform


def pulse(f):
    return sin(t * f)


@cache
def rgb(h):
    return tuple(i / 255 for i in bytes.fromhex(h))


def col(h, a=1):
    if isinstance(h, str):
        c.set_source_rgba(*rgb(h), a)
    elif isinstance(h, tuple):
        c.set_source_rgba(*h[:3], h[3] * a)
    else:
        c.set_source(h)


def tint(h, a):
    return (*rgb(h), a)


def grad(x, y, X, Y, *hs):
    g = cr.LinearGradient(x, y, X, Y)
    for i, h in enumerate(hs):
        g.add_color_stop_rgba(i / (len(hs) - 1), *(tint(h, 1) if isinstance(h, str) else h))
    return g


def glow(x, y, r, h, a=0.5, ry=None):
    tr(x, y, 1, (ry or r) / r)
    g = cr.RadialGradient(0, 0, 0, 0, 0, r)
    for j, b in [(0, a), (0.38, a * 0.41), (1, 0)]:
        g.add_color_stop_rgba(j, *rgb(h), b)
    rec(-r, -r, 2 * r, 2 * r, g)
    end()


def tr(x=0, y=0, z=1, zy=None, rot=0):
    c.save()
    c.translate(x, y)
    c.rotate(rot)
    c.scale(z, z if zy == None else zy)


def end():
    c.restore()


def cam(x=640, y=360, z=1, angle=0):
    j = shake
    c.translate(640 + sin(t * 63) * j, 360 + j * (sin(t * 81) + 0.4 * sin(t * 113)))
    c.rotate(angle + j * 0.00052 * sin(t * 59))
    c.scale(z, z)
    c.translate(-x, -y)


def rec(x, y, w, h, k, a=1):
    col(k, a)
    c.rectangle(x, y, w, h)
    c.fill()


def bg(k):
    col(k)
    c.paint()


def dot(x, y, r, k, a=1):
    if r <= 0:
        return
    col(k, a)
    c.arc(x, y, r, 0, pi * 2)
    c.fill()


def oval(x, y, rx, ry, h, a=1, rot=0):
    tr(x, y, rx, ry, rot)
    dot(0, 0, 1, h, a)
    end()


def poly(k, *xy, a=1):
    col(k, a)
    c.move_to(*xy[:2])
    for i in range(2, len(xy), 2):
        c.line_to(*xy[i : i + 2])
    c.close_path()
    c.fill()


def line(k, w, *xy, a=1):
    col(k, a)
    c.set_line_width(w)
    c.move_to(*xy[:2])
    for i in range(2, len(xy), 2):
        c.line_to(*xy[i : i + 2])
    c.stroke()


def bez(k, w, *xy, a=1):
    col(k, a)
    c.set_line_width(w)
    c.move_to(*xy[:2])
    for i in range(2, len(xy), 6):
        c.curve_to(*xy[i : i + 6])
    c.stroke()


@cache
def path(st):
    q = cr.Context(cr.RecordingSurface(cr.CONTENT_COLOR_ALPHA, None))
    for p in st.split():
        if p == "z":
            q.close_path()
            continue
        v = list(map(float, p[1:].split(",")))
        if p[0] == "m":
            q.move_to(*v)
        elif p[0] == "c":
            q.curve_to(*v)
        elif p[0] == "l":
            q.line_to(*v)
    return q.copy_path()


def P(k, st, a=1, w=0):
    c.append_path(path(st))
    col(k, a)
    if w:
        c.set_line_width(w)
        c.stroke()
    else:
        c.fill()


def cut(st):
    c.append_path(path(st))
    c.clip()


def clip(x, y, w, h):
    c.rectangle(x, y, w, h)
    c.clip()


def layer():
    c.push_group()


def alpha(a):
    c.pop_group_to_source()
    c.paint_with_alpha(clamp(a))


def tip(x, y, X, Y, d, k, a=1):
    u = atan2(Y - y, X - x)
    dx = sin(u) * d
    dy = -cos(u) * d
    poly(k, x, y, x + (X - x) * 0.24 + dx, y + (Y - y) * 0.24 + dy, X, Y, x - dx * 0.27, y - dy * 0.27, a=a)


def scratch(x, y, w, h, k, num=40, a=0.3, seed=32, vert=False):
    u = rng(seed)
    for i in range(num):
        X = u(x, x + w)
        Y = u(y, y + h)
        tip(
            X,
            Y,
            X + w * (u(-0.02, 0.02) if vert else u(0.04, 0.28)),
            Y + h * (u(0.04, 0.27) if vert else u(-0.04, 0.04)),
            u(0.25, 2.2),
            k,
            a * u(0.25, 1),
        )


def patch(x, y, w, h, color, num=35, ang=-0.16, sz=1, a=0.2, seed=123):
    u = rng(seed)
    for i in range(num):
        X = u(x, x + w)
        Y = u(y, y + h)
        L = u(6, 48) * sz
        A = ang + u(-0.18, 0.18)
        tip(X, Y, X + L * cos(A), Y + L * sin(A), u(1, 11) * sz, color, a * u(0.18, 1))


@cache
def words(st, ft, sz):
    q = 2
    font = ImageFont.truetype("C:/Windows/Fonts/" + ft, sz * q)
    x, y, r, b = font.getbbox(st)
    im = Image.new("L", (r - x + 12, b - y + 12))
    ImageDraw.Draw(im).text((6 - x, 6 - y), st, fill=255, font=font)
    mask = cr.ImageSurface(cr.FORMAT_A8, *im.size)
    np.ndarray((im.height, mask.get_stride()), np.uint8, buffer=mask.get_data())[:, : im.width] = np.asarray(im)
    mask.mark_dirty()
    return mask, im.width / q, im.height / q


def txt(st, x, y, sz, h, align=0.5, a=1, ft="STKAITI.TTF", reveal=1):
    mask, w, H = words(st, ft, sz)
    tr(x - w * align, y - H * 0.5, 0.5)
    if reveal < 1:
        clip(2 * w * (1 - reveal), -2, 2 * w * reveal + 2, 2 * H + 3)
    col(h, a)
    c.mask_surface(mask, 0, 0)
    end()
    return w


def ar(st, x, y, sz, h, align=1, a=1, reveal=1):
    return txt(st, x, y, sz, h, align, a, "Amiri-Regular.ttf", reveal)


def sub(st, a=1):
    if a <= 0:
        return
    rec(-5, 539, 1290, 190, grad(0, 540, 0, 725, tint("0d1420", 0), tint("0d1420", 0.64 * a)))
    txt(st, 641, 652, 36, "211921", a=a, ft="simsun.ttc")
    txt(st, 640, 650, 36, "fff5df", a=a, ft="simsun.ttc")


def dust(n=82, scale=1, wind=1, h="ffecbf", a=0.68):
    for i in range(n):
        u = rnd(i + 211)
        v = rnd(i + 555)
        r = (0.5 + u**3 * 3.7) * scale
        x = (rnd(i + 10) * 1500 + wind * (u * 32 + 4) * t + sin(t * 0.82 + i) * 26) % 1500 - 100
        y = (v * 860 - t * (u * 9 + 4) + sin(t * 0.76 + i) * 12) % 860 - 60
        b = a * (0.32 + 0.28 * cos(i + t * 1.45))
        if r > 3:
            glow(x, y, r * 1.65, h, b)
        else:
            dot(x, y, r, h, b)


def grade(cold=0, night=0, flash=0, fade=1):
    global ton
    ton = (cold, night, flash, fade)


def init(Wd):
    global W, H, ctx, inputtex, out, prog, vao, surf, music
    W = Wd
    H = W * 9 // 16
    surf = cr.ImageSurface(cr.FORMAT_ARGB32, W, H)
    ctx = gl.create_standalone_context()
    print("OpenGL", ctx.info["GL_RENDERER"], W, H, flush=True)
    prog = ctx.program(
        vertex_shader="#version 330\nout vec2 uv; void main(){vec2 v=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=v;gl_Position=vec4(v*2.-1.,0.,1.);}",
        fragment_shader=(root / "film/oil.glsl").read_text(),
    )
    inputtex = ctx.texture((W, H), 4)
    inputtex.repeat_x = False
    inputtex.repeat_y = False
    inputtex.use(0)
    noise = ctx.texture(
        (1024, 1024), 4, np.random.default_rng(12).integers(0, 256, (1024, 1024, 4), dtype="uint8").tobytes()
    )
    noise.use(1)
    vao = ctx.vertex_array(prog, [])
    out = ctx.simple_framebuffer((W, H), components=4)
    out.use()
    prog["paper"] = 1
    prog["scene"] = 0
    music = np.load("film/beat.npy")
    return noise


def frame(f):
    global c, t, ton, shake, beat, energy
    t = f / 24
    beat, energy = music[min(f, len(music) - 1)]
    shake = 0
    grade()
    c = cr.Context(surf)
    c.scale(W / 1280, W / 1280)
    c.set_line_join(cr.LINE_JOIN_ROUND)
    c.set_line_cap(cr.LINE_CAP_ROUND)
    bg("212532")
    draw()
    surf.flush()
    inputtex.write(surf.get_data())
    prog["time"] = t
    prog["ton"] = ton
    vao.render(vertices=3)
    return out.read(components=4)


ink = "251e28"
milk = "fff1ce"
red = "cc4635"
navy = "233446"
gold = "efb658"


def eye(x, y, brow, dx, dy, op, slim=1, mom=False):
    tr(x, y, slim, 1)
    # expressive brows and lids
    tr(0, -21 - brow * 3, 1, 1, -brow * 0.175)
    P("39212a", "m-30,8 c-13,-8,2,-7,19,-4 c24,-4,24,1,19,2 c6,2,-6,-5,-30,8")
    bez("6f3c38", 1, -27, 4, -15, -5, -5, -8, 11, -5)
    end()
    bez("9e513c", 1.4, -20, 1, 0, -23, 16, -15, 22, -4, a=0.6)
    if op > 0.065:
        tr(0, 2, 1, op)
        st = "m-23,0 c-10,-13,12,-17,21,0 c15,8,-2,14,-23,0"
        P("ffe3ba", st)
        tr()
        cut(st)
        x0 = dx * 7 + 3
        y0 = dy * 5 - 2
        dot(x0, y0, 11.7, "321c24")
        dot(x0, y0 + 2, 9, "814529")
        dot(x0 + 0.3, y0, 7, "201928")
        dot(x0 + 3, y0 - 2, 2.65, "fffbea")
        dot(x0 - 4, y0 + 4, 1.25, "ffba64")
        end()
        P("291e26", "m-30,-6 c-16,0,-14,-14,4,-13 c14,-13,19,-8,22,1 c8,-19,-7,-3,-20,2 z")
        bez("703432", 1, -14, 5, -4, 12, 10, 11, 15, 7)
        end()
    bez("271924", 2.1, -24, 1, -12, 11 - 25 * op, 12, 9 - 25 * op, 21, 2)
    tip(-20, 1, -30, -3 - 3 * op, 1.6, ink)
    tip(-18, -2 * op, -25, -7 * op, 1.1, ink)
    bez("a55742", 1, -13, 10, -4, 15, 4, 14, 12, 11, a=0.58)
    if mom:
        bez("a55742", 1, -19, 12, -16, 16, -9, 20, 4, 17, a=0.7)
    end()


def hairLocks(sway, friend, back=False):
    u = rng(14 if not friend else 39)
    for i in range(18 if not back else 11):
        x = u(-97, -48) if not back else u(-150, -103)
        y = u(-79, 26)
        r = u(21, 42)
        dot(x, y, r, "221d25" if i % 2 else "32212a")
        for j in range(4):
            bez(
                ["5e3431", "87503a", "b0663b", "140f1e"][j],
                u(1, 3.5),
                x - r,
                y + 3,
                x - r * 0.89,
                y - r * 1.4,
                x + r * 0.87,
                y - r * 1.35,
                x + r * 0.9,
                y - r * 0.18,
                a=u(0.23, 0.63),
            )
            r *= 0.9


def head(x, y, z=1, flip=1, ang=0, brow=0, gaze=(1, 0), sleep=0, smile=0, who=0, mouth=0, tear=0):
    mom = who == 1
    friend = who == 2
    tr(x, y, z * flip, z, ang)
    sway = sin(2.8 * t + who) * 3 + sin(t * 4.2) * 1.6
    op = (1 - sleep) * (
        1
        - max(
            bell(i + who * 0.7, 0.09)
            for i in [
                3.7,
                6.3,
                9,
                13.9,
                18.25,
                22.8,
                27.6,
                32.5,
                35,
                38.1,
                42.0,
                46.1,
                53,
                54,
                59,
                65.7,
                72,
                76.4,
                80.5,
                84,
                88.9,
                92.5,
                94,
                100,
                103,
                107,
                112,
                114.1,
                118,
                123,
                126.2,
                129.5,
                133.6,
                139,
                143.9,
                146,
                147.37,
                150,
                153,
                159,
                163,
                166,
                169,
                173.2,
                176,
                181,
                186.1,
                190,
                193.2,
                196.9,
                201,
                204,
                204.7,
                209.1,
                212,
                216,
                221,
                225,
                227,
                231,
                237,
                242,
                249,
                252,
                257,
                260,
                266,
                271,
                274.6,
                277,
                284,
                290,
                292.5,
                298,
                301,
                304,
                310,
                313,
                318,
                321,
                325,
                329,
                332,
                335,
            ]
        )
    )
    if mom:
        P(
            grad(-125, 0, 56, 64, "142334", "26505a", "192738"),
            "m58,-90 c-14,-188,-141,-113,-143,-37 c-1.49e2,80,-179,118,-196,202 c-140,235,37,196,80,143 l45,78 z",
        )
    else:
        tr(-112, 5, 1, 1, -0.1 + 0.04 * pulse(2.3))
        P("241c24", "m0,-36 c-68,-49,-89,42,-63,88 c18,121,-72,145,-12,187 c78,133,51,62,50,8 z")
        for i in range(14):
            Y = 32 + i * 10
            X = -35 * cos(i * 0.29) + sway * (i / 6)
            dot(X, Y, 33 - i * 0.95, "241d28")
            bez(
                "864334",
                2,
                X - 30 + i * 0.8,
                Y - 11,
                X - 24,
                Y - 24,
                X + 20,
                Y - 13,
                X + 25 - i * 0.8,
                Y + 8,
                a=0.6,
            )
        end()
        hairLocks(sway, friend, True)
    face = (
        "m-84,-25 c-7,-142,88,-87,95,-39 c101,-20,88,0,94,13 l104,32 c105,36,97,39,94,40 c95,53,90,68,84,76 c77,92,72,107,59,110 c39,116,-4,102,-28,82 l-62,68 z"
        if mom
        else "m-84,-25 c-47,-138,78,-105,91,-51 c98,-28,87,-18,93,4 l101,25 c106,32,95,36,93,37 c98,52,86,73,76,81 c69,92,61,101,53,102 c29,107,-18,89,-42,64 l-71,54 z"
    )
    P(
        grad(-57, 11, 95, -9, "803936", "c06748", "e79865", "ffbd81")
        if not friend
        else grad(-57, 11, 95, -9, "622d32", "a45037", "cc7047", "eda466"),
        face,
    )
    tr()
    cut(face)
    P("9e483b", "m-68,9 c31,-1,-23,-100,77,-60 l97,-53 l70,-109 l-91,-98 z", 0.83)
    P("883632", "m-57,-18 c-40,12,-28,34,-24,62 c-7,86,40,93,68,105 l-48,94 l-85,57 z", 0.69)
    P("a24c39", "m62,-22 c21,-35,0,-17,-8,-1 c20,-13,38,-6,59,4 l16,23 l8,-40 z", 0.44)
    glow(24, 40, 46, "d73832", 0.74, 27)
    patch(-27, 21, 54, 27, "f3774f", 18, -0.37, 0.42, 0.29)
    for i in range(10):
        dot(rnd(i) * 38 + 5, rnd(i + 10) * 11 + 30, 1.1, "8c362f", 0.47)
    P("ffda96", "m58,19 l49,31 l72,28 l77,12 z", 0.7)
    P("a64839", "m75,10 l71,34 l85,42 l98,36 l85,28 z", 0.48)
    P("ffe6ad", "m86,-58 l79,-31 l90,3 l90,21 l101,32 l86,43 l81,73 l61,103 l112,100 l122,-51 z", 0.62)
    patch(-31, 61, 55, 18, "ee9365", 18, 0.44, 0.38, 0.38, 432)
    end()
    P("542931", face, 0.85, 1.8)
    dx, dy = gaze
    eye(79, -2, brow, -0.1 + dx, dy, op, 0.44, mom)
    eye(27, 0, brow, dx, dy, op, 0.95, mom)
    bez("894238", 1.6, 75, 35, 78, 31, 80, 33, 83, 35)
    by = 62 if mom else 58
    tr(63, by, 1, 1, 0.04)
    oval(4, 4, 11, 3.4, "ac463d", 0.7)
    if mouth > 0.01:
        oval(3, 2, 12, 2 + mouth * 5, "622733")
    bez("692837", 2.4, -12, -4 * smile, -2, smile * 3 - 2, 7, smile * 1.5, 17, -2 * smile - 1)
    tip(2, 7, 10, 6, 1.2, "ffc38d")
    end()
    if tear:
        bez("fffbe0", 2, 15, 7, 12, 15, 15, 21, 13, 13 + tear * 48, a=tear * 0.5)
        oval(13, 14 + tear * 48, 2.2, 4, "ffedca", tear * 0.83)
        dot(15, 10, 2, "fff9ee", 0.94)
    if mom:
        P("1d1c25", "m-64,16 c-36,35,-3,-36,22,-48 c51,-61,75,-55,92,-32 c84,-85,25,-118,-51,-83 z")
        P(
            grad(-90, -70, 25, 113, "45777c", "24414f", "142532"),
            "m72,-91 c4,-158,-129,-99,-122,0 c-125,78,-143,134,-176,190 c-135,171,-128,171,-75,172 c-36,180,3,165,41,146 c77,129,87,107,91,66 c75,118,45,118,-1,83 c-79,30,-26,-77,44,-79 c79,-79,95,-32,94,-18 c103,-41,92,-77,72,-91",
        )
        P("62918a", "m92,-37 c55,-143,-61,-72,-49,12 c-9,-116,80,-73,92,-37")
        P("13232e", "m-89,37 c-11,123,43,143,84,94 c-33,194,-91,76,-89,37")
        for i in range(10):
            bez("72a59a", 2, -120 + i * 2, 68 + i * 9, -92, 167 + i, 4, 169 - i * 2, 47, 140 - i, a=0.35)
        bez("f5bc7f", 2.5, -101, -54, -42, -132, 83, -130, 94, -43, a=0.77)
    else:
        hairLocks(sway, friend)
        P("241d26", "m-98,35 c-174,-110,18,-175,81,-85 c69,-91,64,-71,30,-53 c-21,-25,-27,-10,-45,44 z")
        u = rng(311 + who)
        for i in range(31):
            v = i / 30
            X = -105 + v * 176
            Y = -54 - 64 * sin(pi * v) ** 0.7 + u(-8, 4)
            r = u(12, 25)
            dot(X, Y, r, "2b1d24" if i % 2 else "261c23")
            bez(
                "c27845",
                u(1, 4),
                X - r,
                Y,
                X - r * 0.81,
                Y - r * 1.13,
                X + r * 0.7,
                Y - r * 1.47,
                X + r,
                Y + 4,
                a=u(0.24, 0.55),
            )
        for i in range(23):
            X = u(-64, -22)
            Y = u(-22, 6)
            bez(
                ["714036", "3b2630", "ae5a37"][i % 3],
                u(0.6, 3.3),
                X,
                Y,
                X + u(-26, 18),
                -79,
                37,
                -115,
                u(55, 82),
                -75,
                a=0.63,
            )
        for i in range(4):
            bez(
                "392128",
                2.6 - i * 0.56,
                59 - i * 6,
                -86,
                11 - i * 6,
                -44,
                35 + sway * 2,
                -32,
                11 + sway + i,
                -22,
                a=0.87,
            )
        oval(-45, 30, 18, 24, "c06747", 1, -0.37)
        bez("8b3c37", 3, -56, 32, -60, 10, -42, 9, -39, 36)
        dot(-38, 49, 3.4, "ffcf77")
        bez("281d24", 3, -62, -6, -19, -1, -47, 46, -16 + sway, 47)
        bez("3e2225", 1.5, -49, -18, -6, 2, -49, 46, -8 + sway, 56)
        tr(-115, -28, 1, 1, sway * 0.05)
        R = gold if friend else red
        P(R, "m7,0 c-9,-34,-34,-45,-47,-39 c-39,-4,-41,11,0,10 l-44,43 l-17,34 l-12,55 l8,12 z")
        P("fff3c3", "m-33,-32 l2,5 l-35,-15 z", 0.55)
        dot(1, 3, 10, R)
        end()
        if friend:
            bez("fbd381", 9, -80, 18, -111, -118, 38, -142, 76, -76)
    end()


# hand-embroidered sleeves
def embroider(x, y, n, z, k="fff1c8"):
    tr(x, y, z)
    for i in range(n):
        X = i * 19
        line(k, 1.7, X - 8, 0, X, -9, X + 8, 0, X, 9, X - 8, 0, a=0.85)
        poly("d1533c", X, -5, X + 4, 0, X, 5, X - 4, 0)
        dot(X, 0, 1.65, k)
        line(k, 1.35, X - 5, -10, X + 5, -10, a=0.62)
        line(k, 1.35, X - 5, 10, X + 5, 10, a=0.62)
    end()


def cloth(who):
    return [
        ("472235", "a03932", "d55137", "ff9560"),
        ("101d2c", "17404b", "336268", "8cb3a4"),
        ("614232", "a97532", "dca649", "ffda87"),
        ("232840", "3d4656", "596673", "b5a989"),
    ][who]


def body(x, y, z=1, flip=1, ang=0, brow=0, gaze=(1, 0), sleep=0, smile=0, who=0, mouth=0, tear=0, lean=0):
    tr(x, y, z * flip, z)
    tr(0, 83, 1, 1, lean)
    c.translate(0, -83)
    a, b, d, e = cloth(who)
    shape = "m-35,95 c-99,112,-98,150,-103,214 c-109,296,-112,286,-139,401 l90,428 l116,394 c58,330,74,250,82,191 c84,153,58,124,21,103 z"
    P(grad(-99, 190, 84, 213, a, b, d), shape)
    P(a, "m-53,160 c-109,226,-55,345,-128,399 l-79,404 c4,392,60,345,82,303 l-19,325 l46,267 l-19,277 z", 0.63)
    P(e, "m56,139 c82,170,85,198,66,254 l41,271 l71,206 z", 0.65)
    tr()
    cut(shape)
    patch(-106, 147, 180, 259, d, 49, -1.2, 1, 0.38)
    for i in range(5):
        tr(9 + i * 16, 154, 1, 1, 1.59)
        embroider(0, 0, 5, 0.64)
        end()
    end()
    P(grad(0, 78, 11, 139, "603033", "cb734f"), "m-35,58 l-31,106 c-15,149,36,145,36,114 l26,76 z")
    bez(e, 5, -41, 103, -24, 154, 39, 150, 41, 116)
    end()
    head(
        0, 2 * sin(t * 2.5 + who), 1, 1, ang + 0.014 * sin(t * 2 + who), brow, gaze, sleep, smile, who, mouth, tear
    )
    end()


def palm(x, y, scale=1, ang=0, side=1, grip=False):
    tr(x, y, scale, scale * side, ang)
    skin = grad(10, -26, 7, 30, "ffcb89", "dd875b", "ac4c3a")
    if grip:
        P(skin, "m-23,-14 c7,-19,21,-47,48,-34 c75,-22,80,6,72,12 l50,18 c38,34,14,26,2,20 l-22,14 z")
        for i in range(4):
            X = 56 - i * 12
            Y = -25 + i * 2
            oval(X, Y + 23, 9, 22, grad(X - 8, 0, X + 8, 0, "ac4e39", "ed9863", "ffc489"), 1, -0.32)
            bez("85352e", 1, X - 3, 0, X, 8, X + 7, 13, X + 6, 20)
        oval(26, -16, 30, 10, "f5aa71", 1, -0.17)
    else:
        P(
            skin,
            "m-32,-17 l-3,-18 c25,-38,46,-23,62,-22 l103,-20 c111,-20,111,-12,101,-10 l63,-6 l93,-3 c104,-2,102,6,92,7 l61,8 l81,10 c90,11,87,18,80,19 l52,19 c67,24,61,29,50,29 l23,26 l-7,15 l-32,17 z",
        )
        P("f8af76", "m2,-11 c16,-10,55,-55,70,-47 c77,-40,54,-28,48,-13 l42,-5 z")
        bez("a4503b", 1.4, 23, -6, 44, -11, 45, -33, 69, -42)
        tip(50, -7, 99, -9, 2, "b25a40")
        tip(39, 7, 86, 8, 1.4, "b25939")
        oval(100, -16, 6, 2, "ffe0b1", 0.78)
    end()


def arm(x, y, X, Y, xx, yy, z=1, who=0, hand=1, grip=False, ang=None, side=1):
    a, b, d, e = cloth(who)
    line(a, 77 * z, x, y, X, Y, xx, yy)
    line(b, 66 * z, x - 3, y - 5 * z, X, Y - 6 * z, xx, yy - 3 * z)
    tip(x - 30 * z, y, X, Y, 26 * z, d, 0.45)
    dist = hypot(xx - X, yy - Y)
    r = atan2(yy - Y, xx - X)
    tr(xx, yy, z, z, r)
    P(grad(0, -38, 0, 39, d, b, a), "m-60,-37 l7,-32 l11,34 l-54,41 z")
    tr(-18, -27, 1, 1, pi / 2)
    embroider(0, 0, 4, 0.91)
    end()
    tip(-dist / z, -24, -43, -34, 8, e, 0.72)
    for i in range(3):
        tip(-65 + i * 9, 16, -42, -24, 5, a, 0.6)
    end()
    if hand:
        palm(xx, yy, z * 0.81 * hand, r if ang == None else ang, side, grip)


def legs(x, y, z, step=0, ang=0, flip=1):
    tr(x, y, z * flip, z, ang)
    for j in (-1, 1):
        X = j * 41 + step * j * 59
        Y = -abs(step) * 9 + j * step * 8
        line("202335" if j == -1 else "303547", 57, 30 * j, -191, 42 * j + 23, -97 + Y, X, Y - 22)
        tr(X, Y, 1, 1, 0.13 * j * step)
        P("241b26", "m-24,-40 l21,-39 c37,-19,83,-29,76,-7 l68,3 l-23,1 z")
        tip(-20, -2, 75, -3, 4, "f8c084")
        for i in range(3):
            line("c18656", 2, 22 + i * 8, -22, 35 + i * 7, -28)
        end()
    end()


def key(x, y, z, ang=0):
    tr(x, y, z, z, ang)
    for i, h in [(0, "3d2322"), (-3, "edb65e"), (-5, "ffe7a0")]:
        col(h)
        c.set_line_width(7 if i != -5 else 1.8)
        c.arc(i, 0, 16, 0, pi * 2)
        c.stroke()
        line(h, 10 if i != -5 else 2, i, 17, i, 95, i + 19, 95)
        line(h, 8 if i != -5 else 2, i, 75, i + 15, 75, i + 15, 80)
    end()


def pencil(x, y, z=1, ang=-1.12):
    tr(x, y, z, z, ang)
    poly("f6ce8b", 0, 0, 24, -7, 24, 7)
    poly(ink, 0, 0, 8, -2.8, 8, 2.8)
    rec(23, -7, 151, 14, grad(0, -7, 0, 7, "ffce55", "d5822c", "823522"))
    rec(161, -7, 12, 14, grad(0, -7, 0, 7, milk, "a89376", "504943"))
    rec(173, -6, 12, 12, "db6151")
    end()


# Gaza by the sea
def sky(night=0, storm=0, stars=False):
    bg(
        grad(
            0,
            -80,
            0,
            590,
            *(
                ["111933", "284866", "db8866"]
                if night
                else ["60737e", "d7a98b", "ffdcab"]
                if storm
                else ["42869b", "f7d096", "fff2ba"]
            ),
        )
    )
    u = rng(305)
    for i in range(14):
        x = (u(-500, 1700) + t * (4 + i * 0.47)) % 2300 - 560
        y = u(-60, 432)
        tr(x, y, u(0.45, 1.4))
        for j in range(13):
            X = u(-60, 300)
            Y = u(-32, 21)
            tip(X, Y, X + u(48, 301), Y - u(2, 20), u(2, 35), "b3af9e" if night else "ffe8c0", u(0.027, 0.14))
        end()
    if stars:
        for i in range(138):
            x = u(-100, 1470)
            y = u(-70, 551)
            r = u(0.4, 2.4)
            v = 0.5 + 0.45 * sin(1.6 * t + i)
            if i % 12 == 1:
                glow(x, y, 11, milk, v)
                line(milk, 0.85, x, y - 6, x, y + 6, a=v)
                line(milk, 1, x - 4, y, x + 4, y, a=v)
            dot(x, y, r, milk, v + 0.1)
    elif not night:
        glow(840, 213, 399, "ffe994", 0.85)
        dot(840, 213, 57, "fff0c1", 0.97)
    else:
        glow(784, 287, 443, "ffb777", 0.27)


def city(y=454, night=0, x=0, haze=0.2):
    tr(x, y)
    u = rng(53)
    rec(-1800, -67, 5100, 210, grad(0, -65, 0, 0, "507f87", "79a5a0") if not night else "335572")
    for i in range(112):
        X = u(-440, 1740)
        Y = u(-63, -13)
        tip(X + sin(i + t * 2) * 8, Y, X + u(44, 214), Y - 3, u(1, 4), "ffe9a7", 0.42)
    for j in range(2):
        X = -611
        for i in range(49):
            w = u(34, 106)
            Y = u(-152, -16) + 85 * j
            h = (
                (["c28a67", "bf8263", "966a59", "d59562"] if j else ["cda580", "f3c68e", "d4a47a", "cd906a"])[
                    i % 4
                ]
                if not night
                else ["28344a", "39455b", "425470", "293147"][i % 4]
            )
            rec(X, Y, w, 375, h)
            rec(X, Y, w * 0.2, 332, "413041", 0.44)
            rec(X - 3, Y - 4, w + 6, 4, milk, 0.58 if not night else 0.13)
            if i % 3:
                rec(X + 11, Y - 15, 16, 15, "443540", 0.7)
                oval(X + 19, Y - 15, 8, 2, "634749")
            if i % 4 == 0:
                line(ink, 1, X + 33, Y, X + 33, Y - 50, X + 38, Y - 70)
                line(ink, 1, X + 18, Y - 45, X + 47, Y - 46)
            for n in range(int(w // 19)):
                for k in range(3):
                    rec(
                        X + 7 + n * 18,
                        Y + 9 + k * 25,
                        9,
                        14,
                        "ffd274" if night and u(0, 1) < 0.22 else "2f2c40",
                        u(0.35, 0.9),
                    )
            X += w - 2
            if X > 1950:
                break
        if not j:
            tr(681, -60)
            rec(-8, -168, 16, 220, "c78e66")
            rec(-7, -170, 6, 220, "9b6856")
            rec(-13, -121, 26, 7, "845a47")
            poly("966451", -8, -165, 0, -204, 8, -165)
            dot(-59, 6, 39, "b38359")
            rec(-110, 0, 80, 65, "ce956a")
            line("986352", 2, -59, -45, -59, -22)
            end()
        rec(-650, -260, 2900, 620, "f6d7a6" if not night else "607797", haze)
    end()


def laundry(x, y, w, sag=55, z=1, seed=832):
    tr(x, y, z)
    u = rng(seed)
    bez("352d37", 2.3, 0, 0, w * 0.32, sag * 1.3, w * 0.68, sag * 1.3, w, 0)
    for i in range(7):
        v = 0.08 + i * 0.129
        X = v * w
        Y = sag * 3.9 * v * (1 - v)
        tr(X, Y, u(0.59, 1.17), rot=0.23 * (0.5 - v) + 0.14 * sin(t * 2 + i * 0.6) + 0.07 * sin(t * 4 + i))
        h = ["7a4641", "fbdfae", "488184", "f3d0a3", "b34434", "243747", "ecb059"][i]
        d = sin(3 * t + i) * 9
        poly(h, -32, 0, 30, 0, 35 + d, 85, 6 + d, 82, -28 + d, 91)
        if i % 2 == 0:
            poly(h, -29, 0, -58, 34, -35, 46, -14, 20, 18, 34, 42, 43, 50, 29, 27, 0)
        tip(3, 2, 15 + d, 82, 7, ink, 0.29)
        tip(-24, 7, -16 + d, 89, 7, milk, 0.43)
        tip(19, 5, 32 + d, 57, 5, milk, 0.23)
        for k in (-1, 1):
            line("5c4336", 5, 24 * k, -6, k * 24, 7)
        end()
    end()


def plant(x, y, z=1, h="324949", lit="999553", flowers=1):
    tr(x, y, z)
    u = rng(19)
    for i in range(7):
        X = u(-140, 156) + sin(t * 2 + i) * 7
        Y = u(-253, -72)
        bez(h, 3, 0, 0, 6, Y * 0.5, 0.6 * X, Y * 0.84, X, Y)
        for j in range(7):
            v = 0.31 + 0.11 * j
            a = X * v * v
            b = Y * (v * 1.48 - v * v * 0.48)
            tip(
                a,
                b,
                a + (-1) ** j * u(19, 72) + 5 * sin(i + t * 4),
                b - u(-13, 45),
                u(6, 20),
                [h, lit, h, "5e6d46"][j % 4],
            )
        if flowers:
            for j in range(13):
                dot(X + u(-23, 22), Y + u(-18, 28), u(4, 12), ["9a2835", "b83234", "e66146", "ec9d60"][j % 4])
    poly("a34935", -62, -12, 57, -12, 40, 91, -46, 91)
    rec(-70, -19, 140, 25, "c76740")
    tip(-54, 6, -39, 91, 36, "561f2c", 0.57)
    end()


def wood(x, y, w, h, vert=False):
    rec(x, y, w, h, grad(x, y, x + w if vert else x, y if vert else y + h, "dfa863", "935538", "562f30", "8c4835"))
    scratch(x, y, w, h, "321d27", 27, 0.45, 5, vert)
    scratch(x, y, w, h, milk, 17, 0.49, 964, vert)
    line("ffe299", 3, x, y + h, x, y, x + w, y)


def curtain(x, y, z=1, flip=1, wind=1, color="fff2d8"):
    tr(x, y, z * flip, z)
    w = wind * (58 * sin(2 * t) + 15 * sin(4 * t))
    d = 31 * sin(t * 2.3)
    for i in range(9):
        X = i * 26
        col(color, 0.5 if i % 2 else 0.29)
        c.move_to(X, -40)
        c.curve_to(X + 34, 147, X + 98 + w, 379, X + 87 + w + d, 818)
        c.line_to(X + 124 + w + d, 818)
        c.curve_to(X + 139 + w, 380, X + 80, 132, X + 51, -40)
        c.fill()
        bez("fff4ca", 3, X + 48, -40, X + 80, 132, X + 132 + w, 333, X + 124 + w + d, 818, a=0.52)
    end()


def window(opened=0, night=0):
    sky(night, stars=night)
    city(424, night, -60 * pulse(0.39))
    laundry(136, 234, 1113, 93, 1.05)
    if not night:
        glow(793, 228, 507, "ffe2a1", 0.55)
    for x, sg in [(152, 1), (1128, -1)]:
        tr(x, 0, (1 - opened * 0.7) * sg, 1)
        rec(0, -24, 490, 682, "73aeb7", 0.16)
        for i in range(2):
            wood(0, 98 + i * 248, 486, 23)
        wood(465, -69, 28, 708, 1)
        poly(milk, 0, 0, 153, 0, 477, 451, 480, 561, a=0.11)
        end()
    for x in (-431, 1134):
        rec(x, -320, 581, 1440, grad(x, 0, x + 564, 0, "331f2d", "996043", "382433"))
    for x in (122, 1116):
        wood(x, -102, 48, 882, True)
    wood(-143, 569, 1610, 81)
    rec(-231, 644, 1720, 512, grad(0, 645, 0, 765, "553339", "ae6846"))
    curtain(7, -60, 0.91, 1, 0.5 + opened)
    curtain(1336, -32, 0.97, -1, opened)
    plant(988, 513, 0.63)
    if night:
        rec(-210, -199, 1780, 1150, "152942", 0.34)
    else:
        glow(899, 174, 549, "ffda7d", 0.25)
        poly(milk, 704, -55, 970, -50, 423, 745, 103, 735, a=0.12)


def bread(x, y, z=1, ang=0):
    tr(x, y, z, z, ang)
    oval(1, 12, 111, 52, "4a2026", 0.62)
    oval(0, 0, 110, 57, grad(0, -56, 0, 63, "ffda85", "db843e", "914023"))
    u = rng(58)
    for j in range(92):
        a = u(-pi, pi)
        r = sqrt(u(0, 0.88))
        oval(
            101 * r * cos(a),
            54 * r * sin(a),
            u(2, 14),
            u(1, 6),
            "843520" if j % 3 else "ffe090",
            u(0.23, 0.8),
            a * 0.17,
        )
    for i in range(33):
        oval(u(-76, 76), u(-31, 27), 3, 1.3, "ffecab", 0.72, u(0, 3))
    end()


def cup(x, y, z=1):
    tr(x, y, z)
    oval(-33, 7, 152, 24, "492438", 0.5)
    bez("432b31", 19, 64, -125, 168, -162, 135, -54, 74, -53)
    bez("c4b88d", 13, 64, -130, 168, -167, 135, -54, 73, -56)
    P(
        grad(-97, -65, 99, -73, "743e36", "efae77", "fff0c2", "bd7854"),
        "m-91,-152 l89,-152 l70,-11 c68,10,-71,10,-76,-11 z",
    )
    for i in (-1, 1):
        bez("22757a", 6, -84, -100 + i * 13, -13, -77 + i * 13, 47, -91 + i * 13, 83, -102 + i * 13)
    for i in range(-3, 4):
        dot(i * 21, -88 - i * i * 1.2, 5, "267479")
    oval(0, -153, 94, 24, "29474b")
    oval(0, -150, 87, 18, "b89067")
    oval(0, -144, 80, 14, "fff0c4")
    for i in range(6):
        Y = -150 - (t * 57 + i * 44) % 212
        X = 28 * sin(t * 2 + i) + 11 * sin(t * 4 + 0.6 * i)
        glow(X, Y, 31, milk, 0.31 * s(-366, -220, Y), 67)
        bez(milk, 4, X, Y, X + 33, Y - 41, X - 50, Y - 66, X + 7, Y - 116, a=0.26 * s(-340, -172, Y))
    end()


def table(y=505):
    rec(-1100, y, 3400, 840, grad(0, y, 0, y + 275, "eaaa68", "a65638", "562d34"))
    for i in range(4):
        line("562b2a", 4, -620, y + 71 * i, 1930, y + 71 * i - 5, a=0.81)
    scratch(-350, y, 1640, 353, "64322e", 116, 0.44)
    patch(-300, y, 1640, 219, "ffe39a", 85, -0.08, 1.36, 0.42)


def dog(x, y, z=1, look=0, run=0):
    tr(x, y, z)
    oval(-36, 0, 193, 17, "372531", 0.44)
    tr(0, -11 * abs(run))
    bez("b95731", 26, -98, -97, -189, -115, -181, -193 + sin(10 * t) * 47, -217, -174 + sin(10 * t) * 51)
    bez(
        "f4dfad",
        24,
        -184,
        -153 + sin(10 * t) * 33,
        -188,
        -171 + sin(10 * t) * 36,
        -200,
        -182 + sin(10 * t) * 46,
        -217,
        -174 + sin(10 * t) * 51,
    )
    for i in (-1, 1):
        for X in (-94, 52):
            D = run * i * 49 + X + i * 12
            line(
                "7b3c31" if i == 1 else "dc8748",
                29,
                X,
                -93,
                D - 5,
                -31,
                D,
                -7 + 9 * abs(run),
                D + 20,
                -6 + 9 * abs(run),
            )
    oval(-25, -108, 123, 65, grad(-26, -168, 0, -40, "ffc67a", "b45a34", "632432"))
    oval(36, -105, 64, 65, "fff0c1")
    oval(-23, -117, 51, 37, "8c3d29")
    tr(78, -133 - 38 * look, 1, 1, 0.41 - look * 1.04 + 0.055 * sin(5 * t))
    oval(0, -23, 71, 63, "e59147")
    oval(-48, -15, 39, 73, "622e2d", 1, 0.25 * sin(6 * t))
    oval(51, -29, 28, 34, "8e422b")
    oval(76, 5, 61, 30, "ffe7ac")
    oval(122, -7, 17, 13, ink)
    oval(36, -29, 10, 13, ink)
    dot(40, -34, 4, milk)
    oval(79, 35 + 3 * pulse(9), 12, 19, "dc6957", 1, -0.3)
    bez("58272b", 4, 48, 7, 55, 29, 97, 31, 115, 15)
    end()
    bez("a2282b", 11, 18, -156, 18, -131, 83, -87, 108, -127)
    dot(79, -102, 11, "ffb645")
    end()
    end()


def book(x, y, z=1, angle=0, first=1, correct=1, second=0, closed=0):
    tr(x, y, z, z, angle)
    rec(-482, -310, 997, 665, "462b37", 0.51)
    for j in range(6):
        rec(-490 - j, -321 - j, 980, 651, ["12404d", "377376", "b68f61", "ffecc0", "cbb589", "fff1ca"][j])
    rec(-483, -322, 971, 641, grad(-480, -314, 510, 302, "ead7ad", "fff3d2", "d1b28d"))
    for j in range(11):
        line("7996a0", 1.25, -466, -200 + j * 48, 459, -201 + j * 48, a=0.62)
    line("af4040", 1, 398, -309, 398, 311)
    line("af4040", 1, 403, -309, 403, 311)
    rec(-11, -320, 36, 635, grad(0, 0, 20, 0, tint("7a493c", 0), tint("7a493c", 0.09), tint("7a493c", 0)))
    ar("مريم", 360, -247, 70, "2f4550")
    ar("غزة، شارع الزيتون، بناية ١٧", 357, -85, 49, "2b3a45", reveal=first)
    ar("الطابق ٢", -142, -85, 47, "303949", reveal=s(0.86, 1, first))
    if correct > 0:
        line("543837", 3, -248, -92, -248 - 36 * s(0, 0.35, correct), -69)
        line("543837", 2, -251, -69, -251 - 31 * s(0, 0.35, correct), -99)
        ar("٣", -306, -92, 54, "1f3945", reveal=s(0.4, 1, correct))
    if second > 0:
        ar("مدرسة الأمل  ــ  الخيمة ٦", 356, 64, 56, "273f4d", reveal=second)
    u = rng(1)
    # the child's drawing in the corner
    tr(-327, 179, 0.88, rot=-0.11)
    for i in range(4):
        X = u(-3, 3)
        line("22767a", 2, X - 81, -19, -81, 84, 69, 81, 70, -13 + X, -80, -15, a=0.68)
        line("ac3a30", 3, -100, -12, X - 2, -92, 91, -12, -95, -11 + X, a=0.67)
        line("78604c", 2, -18, 77, -20, 36, 5, 37, 7, 82, a=0.47)
        for j in (-54, 32):
            line("216164", 1.9, j, 4, j + 3, 26, j + 23, 24, j + 26, 6, j, 7, a=0.64)
    for i in range(16):
        tip(u(-79, 54), -18, u(-15, 18), -75, 3, "bf4939", 0.57)
    for i in range(16):
        a = i * 0.393
        line("de9335", 2, 128 + cos(a) * 32, -79 + sin(a) * 32, 129 + cos(a) * u(38, 55), -80 + sin(a) * u(38, 55))
    dot(128, -78, 24, "efaa39")
    end()
    if closed:
        tr(-493, -327, closed, 1)
        rec(0, 0, 988, 649, grad(0, 0, 1047, 550, "193747", "337377", "24565e"))
        patch(40, 23, 815, 595, "88afa1", 101, -0.7, 1.4, 0.28)
        line("e9ca84", 4, 30, 19, 961, 19, 961, 628, 31, 628, 31, 19)
        rec(305, 134, 407, 207, "f0dab1")
        ar("مريم", 509, 240, 83, ink, 0.5)
        embroider(37, 540, 33, 1.5)
        end()
    end()


def writehand(x, y, z=1, ang=-1.01):
    tr(x, y, z)
    tr(183, 108, 1, 1, 0.69)
    rec(0, -68, 710, 132, grad(0, -68, 0, 66, "ffbe80", "c36a44", "8c3935"))
    rec(85, -85, 600, 170, grad(0, -84, 0, 79, "ea6640", "ad3c32", "592031"))
    tr(127, -73, 1, 1, 1.57)
    embroider(0, 0, 5, 1.83)
    end()
    end()
    P(
        grad(50, -28, 132, 165, "ffbe7a", "df8755", "a84737"),
        "m204,40 c156,-28,80,-74,27,-18 l38,23 l11,58 c-2,91,20,114,56,116 c115,140,133,134,170,168 l244,78 z",
    )
    for j in range(3):
        oval(69 + j * 13, 79 + j * 14, 58 - j * 7, 18, "ad543b", 1, 0.23)
        oval(65 + j * 13, 74 + j * 14, 58 - j * 7, 18, "ea925b", 1, 0.23)
    pencil(0, 0, 1.57, ang + 0.38)
    P("f4a966", "m163,21 c91,-87,9,-44,24,1 c7,9,18,39,45,42 l94,61 c144,73,156,40,163,21")
    bez("b25b42", 2, 21, 6, 30, 34, 73, 51, 93, 55)
    oval(46, 18, 18, 10, "ffca92", 1, 0.53)
    if t > 271 or t < 14:
        bez("be6446", 33, 104, -28, 57, -61, 25, -45, 22, -21)
        bez("ffae71", 29, 104, -31, 54, -59, 22, -50, 22, -24)
        oval(22, -26, 9, 9, "ffc887")
    end()


def rubble(x, y, z=1, n=88, seed=89):
    tr(x, y, z)
    u = rng(seed)
    for i in range(n):
        X = u(-610, 637)
        Y = u(-56, 110) + i * 0.59
        w = u(12, 89)
        tr(X, Y, u(0.82, 1.41), 1, u(-1, 1))
        poly(
            ["61534c", "968273", "4d4848", "ae9580", "645a56"][i % 5],
            -w,
            0,
            -w * 0.54,
            -w * 0.62,
            w * 0.38,
            -w * 0.58,
            w,
            -9,
            w * 0.44,
            w * 0.2,
        )
        poly(
            "efd3a9",
            -w,
            0,
            -w * 0.54,
            -w * 0.62,
            w * 0.38,
            -w * 0.58,
            w * 0.37,
            -w * 0.49,
            -w * 0.5,
            -w * 0.38,
            a=0.66,
        )
        tip(-w, 2, w, 5, w * 0.22, "292833", 0.84)
        end()
    end()


def facade(broken=False):
    sky(storm=broken)
    city(457, 0, -112, 0.31)
    tr()
    u = rng(317)
    # stairs, lower floor and turquoise door
    rec(222, 314, 803, 342, grad(207, 404, 881, 451, "9a563d", "d78b5b", "ffcf8d"))
    rec(222, 552, 803, 108, "3f7978")
    rec(222, 386, 803, 37, "673432")
    rec(615, 421, 177, 242, "744134")
    rec(635, 437, 145, 222, "21525d")
    rec(644, 445, 120, 210, "326e70")
    for j in range(6):
        rec(651 + j * 19, 446, 4, 214, "224e58")
    rec(813, 470, 63, 39, "215167")
    ar("١٧", 844, 488, 28, milk, 0.5)
    for X in (272, 895):
        rec(X, 428, 93, 117, "46333a")
        for i in range(4):
            line("a6543b", 3, X + 9 + 24 * i, 432, X + 9 + 24 * i, 545)
    patch(229, 405, 712, 204, "713d32", 140, -0.61, 1.3, 0.25)
    if not broken:
        rec(322, -42, 694, 411, grad(318, 87, 932, 131, "96523f", "e1a064", "ffd197"))
        patch(331, -20, 655, 350, "994537", 132, -0.84, 1.44, 0.33)
        rec(297, -24, 739, 65, "773e32")
        rec(295, 9, 745, 14, "efa566")
        rec(585, 92, 319, 221, "773c34")
        rec(596, 107, 296, 195, "203744")
        for x in (550, 890):
            rec(x, 95, 57, 222, "24575d")
            for i in range(13):
                line("75a190", 5, x + 4, 108 + i * 15, x + 52, 103 + i * 15)
        if t < 145:
            tr()
            clip(595, 106, 301, 201)
            body(748, 206, 0.405, -1, 0.16 + 0.12 * sin(t * 2), 0, (0.56, 0.53), 0, 0.8)
            end()
        curtain(572, 100, 0.354, 1, 1.2)
        curtain(908, 102, 0.36, -1)
        rec(551, 303, 375, 39, "ffc381")
        plant(857, 270, 0.41)
        rec(314, 359, 727, 26, "603532")
        laundry(910, 147, 751, 108, 0.91)
    else:
        poly(
            "654a44",
            313,
            373,
            327,
            115,
            366,
            109,
            380,
            142,
            411,
            161,
            429,
            143,
            438,
            207,
            487,
            224,
            476,
            261,
            536,
            313,
            562,
            362,
            1014,
            355,
            1019,
            395,
        )
        poly("9c735a", 328, 375, 329, 114, 364, 147, 403, 148, 427, 230, 458, 228, 450, 291, 529, 342, 533, 378)
        for i in range(14):
            X = u(376, 532)
            Y = 159 + (X - 385) * 1.12
            bez("433739", u(1, 4), X - 5, Y + 35, X + 4, Y - 90, X + 57, Y - 40, X + 85, Y - u(3, 86))
        for i in range(15):
            X = u(518, 1014)
            Y = u(320, 365)
            line(ink, 2.4, X, Y + 30, X + 7, Y - 8, X + u(-27, 16), Y - u(0, 65))
        rubble(803, 330, 0.51, 69)
        poly("44363a", 547, 398, 1031, 387, 1095, 436, 774, 411)
        for i in range(23):
            X = u(249, 1019)
            Y = u(386, 540)
            line("66483e", 2.7, X, Y, X + 7, Y + 30, X - 13, Y + 46, X - 4, Y + 72, a=0.81)
        bez("443238", 3, 1013, 359, 1015, 403, 1103, 459, 1391, 228)
    for i in range(12):
        X = 80 + i * 29
        Y = 656 - 26 * i
        rec(X, Y, 158, 32, "773e32")
        rec(X - 6, Y - 5, 164, 11, "f9bd7f")
        line("563536", 5, X, Y - 8, X, Y - 92)
    line("48313a", 9, 68, 574, 420, 255, 526, 255, 526, 355)
    for j in range(4):
        line("613b31", 6, 427 + j * 27, 260, 427 + j * 27, 358)
    rec(-627, 659, 2550, 208, grad(0, 662, 0, 814, "e49e69", "572f33"))
    if broken:
        rubble(626, 625, 1.26, 132)
        for i in range(5):
            tr(890 + i * 74, 542 + i * 45, 0.86, rot=-0.24 + i * 0.15)
            rec(-120, -24, 548, 60, "63504d")
            rec(-120, -24, 551, 13, "d0ad83")
            patch(-123, -7, 475, 32, "24222c", 33, 0, 1.5, 0.63)
            end()
        rubble(153, 691, 0.7, 57, 123)
    else:
        plant(1020, 578, 1.01)
    end()
    for i in range(3):
        bez(ink, 3 + i, -140, -175 + 71 * i, 0, 129 + 65 * i, 166, 205 + i * 49, 355, 84 + i * 36)
    if broken:
        glow(781, 234, 541, "fff2c9", 0.36)


def act1():
    grade(fade=s(0, 1.28))
    tr()
    if t < 6.43:
        cam(732 - t * 31, 335 + t * 21, 0.94 + 0.054 * t, -0.02 + 0.004 * t)
        window(0.43)
        body(377, 276, 1.15, 1, 0.35 + 0.07 * pulse(3), -0.22, (0.65, 0.94), 0.12, 0.42)
        table(518)
        tr(640, 592, 1, 0.55)
        book(0, 0, 0.39, -0.083, 0.25)
        end()
        arm(321, 456, 301, 604, 590 - 10 * t, 554 + 4 * pulse(12), 1.03, grip=True, ang=-0.3)
        pencil(607 - 10 * t, 578 + 5 * pulse(12), 0.95, -1.39 + pulse(7) * 0.08)
        cup(1004, 605, 0.78)
        glow(828, 165, 490, "fff2b4", 0.41)
        plant(36, 803, 1.58)
    elif t < 13.48:
        u = t - 6.43
        cam(642 - u * 16, 333 + 8 * sin(u), 1.065 + 0.027 * u, 0.06 - 0.012 * u)
        table(-120)
        wr = s(6.15, 9.45)
        fix = s(10.87, 12.5)
        book(672, 397, 1, 0, wr, fix)
        poly("754431", 0, 0, 0, 672, 448, 0, a=0.17)
        key(116, 527, 1.21, 0.5)
        e = s(8.8, 9.8) - s(10.74, 11.43)
        arm(34, -294, 103, -88, 192 + 111 * e, -190 + 375 * e, 1.69, 1, ang=0.81 + 0.16 * e)
        lift = (s(9.51, 9.99) - s(10.55, 11.04)) * 124 + s(12.4, 13.6) * 540
        X = mix(1012, 410, wr) + lift * 0.53 - 58 * fix
        writehand(X + 3 * pulse(21), 318 - lift + sin(25 * t) * 7, 1.22, -1.25 + 0.12 * sin(t * 4))
    elif t < 17.82:
        q = s(13, 18.9)
        cam(656 + 87 * q, 359 - 133 * q, 0.94 + 0.52 * q, -0.017 + 0.013 * q)
        facade()
        glow(848, 85, 401, "ffe39c", 0.48)
        plant(-30 - t * 3, 788, 1.59)
    elif t < 25.69:
        u = t - 17.82
        v = s(18.8, 21.84)
        cam(614 + 34 * v, 355 - 12 * v + 12 * sin(u), 1.22 - 0.032 * u)
        window(v)
        body(
            307 + 117 * v,
            283 + 5 * pulse(2) + 20 * s(22, 24),
            1.11,
            1,
            0.17 - 0.38 * v + 0.41 * s(22, 24),
            -0.14,
            (1, 0.5 - 1.04 * v + 1.3 * s(22, 24)),
            0,
            0.74,
        )
        arm(
            260 + 118 * v,
            456,
            418 + 108 * v,
            512 - 73 * v,
            574 + 190 * v,
            372 + 167 * s(21.5, 23.2) - 42 * (bell(23.55, 0.09) + bell(23.97, 0.1)),
            1.12,
            ang=-1.11 + 1.32 * s(21.5, 23.25),
        )
        glow(869, 231, 493, "ffe79b", 0.42 + 0.29 * v)
        for j in range(5):
            X = 1420 - 198 * u + j * 42
            Y = 101 + sin(j * 13) * 46 + j * 10
            bird(X, Y, 0.25, j)
    elif t < 33.5:
        u = t - 25.69
        v = s(26.1, 27.31)
        r = s(27.48, 31)
        cam(659 - 81 * r, 413 + 56 * r, 1.12 + 0.031 * u)
        street()
        dog(
            305 + 321 * r,
            600 + 68 * r + sin(t * 15) * 14 * (1 - s(29, 31)),
            0.71 + 0.67 * r,
            v,
            sin(t * 13) * sin(pi * r),
        )
        tr(1084 + 48 * sin(u * 1.4), 698, 2.44)
        legs(-25, 0, 1, 0.12, 0, -1)
        end()
        plant(41, 746, 1.51)
        glow(849, 183, 670, "ffdb87", 0.28)
    elif t < 41.45:
        u = t - 33.5
        cam(743 - u * 21, 456 - 15 * u, 1.39 - 0.027 * u, -0.022 + 0.004 * u)
        window(0.53)
        push = s(36.75, 38.46)
        body(
            337 + 33 * bell(36, 0.63) - 26 * push,
            276 - 38 * push,
            1.29,
            1,
            0.31 + 0.12 * bell(36, 0.7) - 0.38 * push,
            0.34,
            (0.84, 0.83),
            0.11 + 0.78 * bell(36.4, 0.42),
            0.63,
            0,
            0.49 * bell(36, 0.8),
        )
        table()
        bread(547, 618, 0.77, -0.21)
        arrive = 1 - s(33.5, 35.75)
        X = 698 + 211 * push + 520 * arrive
        Y = 580 - arrive * 163
        arm(1430, 166, 1272, 397, X + 170 + 420 * push, Y - 89 - 230 * push, 1.28, 1, ang=pi, grip=True)
        cup(X, Y, 1.31)
        arm(246, 495, 331, 612, 520 + 199 * push, 517 - 12 * sin(u * 2), 1.29, ang=-0.18)
        glow(721, 169, 391, "fff4c8", 0.32)
    else:
        q = s(41.45, 49.44)
        bite = s(41.61, 43.48) - 0.76 * s(44.3, 47.23)
        cam(418 + 226 * q, 313 - 17 * q, 1.74 - 0.64 * q, 0.023 - 0.034 * q)
        window(0.68)
        X = 388 + 12 * pulse(2.8)
        body(
            X,
            278 + 11 * pulse(2),
            1.24,
            1,
            0.15 - 0.29 * q,
            0.04,
            (0.7, 0.75 - 1.26 * q),
            0.04 + 0.96 * bell(43.7, 0.75),
            0.91,
            0,
            0.69 * bell(43, 0.51),
        )
        table()
        cup(946, 591, 1.09)
        arm(
            348,
            475,
            302 + 55 * bite,
            589 - 24 * bite,
            525 - 24 * bite,
            607 - 222 * bite,
            1.19,
            grip=True,
            ang=-0.93 * bite,
        )
        bread(585 - 57 * bite, 590 - 232 * bite, 0.68 - 0.15 * s(44, 44.7), -0.53 + 0.4 * bite)
        glow(865, 152, 488, "ffde8a", 0.57)
    end()
    dust(83)
    if t < 6.41:
        a = s(0.72, 1.95) - s(4.89, 6.32)
        rec(0, 513, 1280, 220, grad(0, 514, 0, 712, tint("281b28", 0), tint("281b28", a * 0.59)))
        glow(644, 623, 613, "1a1626", 0.94 * a, 132)
        txt("加沙地带  ｜  以色列军事行动期间", 644, 624, 36, "fff4d9", a=a, ft="simsun.ttc")


def street(war=False):
    sky(storm=war)
    city(441, 0, 50, 0.37)
    rec(-600, 420, 2480, 550, grad(0, 420, 0, 834, "c78e6e", "fcd58d", "925c42"))
    poly("815648", -60, -77, 342, 84, 418, 429, -321, 681)
    poly("b87754", 873, 132, 1637, -51, 1741, 643, 884, 428)
    for j in range(4):
        tr(300 - j * 134, 144 - j * 48, 1 + j * 0.28)
        rec(-45, 0, 80, 120, "4c3935")
        rec(-32, 7, 54, 107, "244a4a")
        for i in range(7):
            line("658176", 4, -31, 11 + i * 14, 20, 8 + i * 14)
        end()
    laundry(-100, 54, 1400, 91, 0.91)
    patch(-182, 469, 1542, 254, "7d4334", 103, 0.05, 1.44, 0.32)
    poly("4c2f34", 1462, 350, 1401, 693, 151, 854, 744, 535, a=0.47)
    if war:
        rubble(1145, 448, 0.56, 55)


def bird(x, y, z, i=0):
    tr(x, y, z, 1 * z, 0.11 * pulse(2))
    w = sin(t * 7 + i) * 71
    poly(
        "282833",
        -93,
        w,
        -34,
        w * 0.3 - 11,
        -2,
        0,
        44,
        w * 0.37 - 11,
        90,
        w,
        41,
        w * 0.35 + 6,
        8,
        11,
        -9,
        12,
        -41,
        w * 0.32 + 4,
    )
    tip(-21, 10, 38, 4, 8, "212131")
    end()


def draw():
    if t < 49.44:
        act1()
    elif t < 97.93:
        act2()
    elif t < 147.29:
        act3()
    elif t < 196.98:
        act4()
    elif t < 231.88:
        act5()
    elif t < 271.27:
        act6()
    else:
        act7()


for p in sorted((root / "film").glob("act*.py")):
    exec(p.read_text(encoding="utf8"))
exec(Path("film/run.inc").read_text())
