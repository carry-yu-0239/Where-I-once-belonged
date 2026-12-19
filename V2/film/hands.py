# The same set of articulated digits can be drawn on either side of an object.
def move(pt, dist, theta):
    return pt[0] + dist * cos(theta), pt[1] + dist * sin(theta)


def between(a, b, w):
    return mix(a[0], b[0], w), mix(a[1], b[1], w)


def local(pt, anchor, k, angle=0, side=1):
    return (
        anchor[0] + k * (pt[0] * cos(angle) - side * pt[1] * sin(angle)),
        anchor[1] + k * (pt[0] * sin(angle) + side * pt[1] * cos(angle)),
    )


def joint(P, Q, r1, r2, h, a=1):
    u = atan2(Q[1] - P[1], Q[0] - P[0])
    v = u + pi * 0.5
    poly(h, *move(P, r1, v), *move(Q, r2, v), *move(Q, -r2, v), *move(P, -r1, v), a=a)
    dot(*P, r1, h, a)
    dot(*Q, r2, h, a)


def nail(x, y, k, a, shade=0):
    tr(x, y, k, rot=a)
    P("a75443", "m-4,-3 c1,-5,6,-4,7,-1 c8,3,0,5,-5,3 c-6,1,-6,-2,-4,-3")
    P(grad(-3, -4, 1, 3, "ffe2bd", "e89274"), "m-4,-2.6 c-2,-4,6,-4,6,-1 c8,2,1,4,-4,2.8 c-5,1,-5,-2,-4,-2.6")
    tip(-1, -2, 5, -1, 1, "ffecce", 0.9)
    end()


def digit(A, B, D, r=7, visible=True, dark=False, crease=1):
    # Three phalanges. B is the middle joint. D is the centre of the fingertip.
    angle = atan2(D[1] - B[1], D[0] - B[0])
    u = angle - pi * 0.5
    n = move(B, r, u)
    m = move(B, -r, u)
    hi, midtone, shade = ("f2a76a", "cd7249", "953e33") if dark else ("ffcc91", "ea925f", "b95a42")
    g = grad(*n, *m, hi, midtone, shade)
    joint(A, B, r * 1.11 + 0.68, r + 0.68, "924131")
    joint(B, D, r + 0.68, r * 0.8 + 0.63, "924131")
    joint(A, B, r * 1.11, r, g)
    joint(B, D, r, 0.80 * r, g)
    tip(*move(B, r * 0.65, u), *move(D, r * 0.56, u), r * 0.19, "ffda9f", 0.71)
    if visible and hypot(D[0] - B[0], D[1] - B[1]) > r * 0.6:
        nail(*move(D, -r * 0.31, angle), r * 0.138, angle)
    if crease:
        C = move(B, 1, angle)
        bez(
            "974032",
            0.69,
            *move(C, r * 0.5, u),
            *C,
            *move(C, -r * 0.25, angle),
            *move(C, -r * 0.7, u),
            a=0.62,
        )
        tip(*move(C, r * 0.37, u), *move(C, 0.37 * r, angle), r * 0.094, "f6ab79")


def handbase():
    skin = grad(9, -28, 36, 25, "ffc28a", "ed9965", "cc7048", "aa4c3a")
    P(skin, "m-20,-16 c27,-16,22,-32,53,-27 c60,-26,66,-20,66,-7 l63,17 c55,33,27,29,12,23 l-22,17 z")
    P("90372f", "m-19,11 c26,12,39,28,58,21 c56,32,29,31,9,23 l-20,15 z", 0.42)
    tip(-9, -15, 44, -21, 5, "ffda98", 0.63)
    tip(12, -8, 51, -18, 3, "f8b471", 0.53)
    tip(15, -1, 44, 7, 2, "ab452e", 0.38)


def fingers(close=0, spread=0, point=False, inside=False, subset=(3, 2, 1, 0)):
    for i in subset:
        f = s(0.057 * (3 - i), 0.88 + 0.039 * (3 - i), close)
        if point and i == 0:
            f = 0
        r = [7.12, 7.38, 6.81, 6.2][i]
        x = [52, 55, 51, 44][i]
        y = [-19.8, -6.6, 6.6, 18.4][i]
        L = [52, 59, 52, 42][i]
        base = (x, y)
        lag = (i - 1.22) * (0.048 + spread * 0.127) + 0.018 * sin(3.1 * t - i)
        knuckle = move(base, L * 0.5 * (1 - 0.49 * f), lag + 0.67 * f)
        nailpos = move(knuckle, L * 0.5 * (1 - 0.27 * f), lag + 0.051 + 2.2 * f)
        digit(base, knuckle, nailpos, r, not inside and f < 0.52, inside or i == 3)


def thumb(close, point=False):
    tr(0, -1)
    A = (15, -12)
    B = (39 + 5 * close, -31 + 7 * close)
    D = (67 - 4 * close, -42 + 33 * close)
    if point:
        B = (40, -23)
        D = (55, -12)
    digit(A, B, D, 9.6, True)
    tip(1, -9, 39, -31, 6, "f7ae72", 0.78)
    bez("bb5a3f", 1.07, 12, -4, 25, -1, 34, -16, B[0], B[1] + 9, a=0.71)
    end()


def palm(x, y, scale=1, ang=0, side=1, grip=False, point=False):
    tr(x, y, scale, scale * side, ang)
    g = float(grip)
    handbase()
    fingers(g, 0.27 * (1 - g), point)
    thumb(g, point)
    end()


def sleeve(x, y, X, Y, xx, yy, z, who):
    a, b, d, e = cloth(who)
    # Loose upper sleeve and tapered forearm pivot at the same elbow.
    A = (x, y)
    B = (X, Y)
    D = (xx, yy)
    v = atan2(Y - y, X - x)
    r = atan2(yy - Y, xx - X)
    for P0, Q, v0, R, S in [(A, B, v, 38, 34), (B, D, r, 33, 25.5)]:
        M = between(P0, Q, 0.5)
        g = grad(*move(M, -z * 36, v0 + pi / 2), *move(M, z * 37, v0 + pi / 2), d, b, b, a)
        joint(P0, Q, z * (R + 1.6), z * (S + 1.5), a)
        joint(P0, Q, z * R, z * S, g)
        tip(*move(P0, z * R * 0.63, v0 - pi * 0.5), *move(Q, z * (S - 10), v0 - pi * 0.5), 4 * z, e, 0.53)
    tr(xx, yy, z, z, r)
    L = hypot(xx - X, yy - Y) / z
    for j in range(3):
        tip(-L + 10 + j * 11, 23, -L + 33 + j * 10, -18, 6, a, 0.51)
        tip(-58 - j * 11, 19, -39 - j * 8, -14, 3.7, d, 0.52)
    P(grad(0, -33, 0, 34, d, b, a), "m-49,-32 l3,-28 c-6,-5,-3,23,4,28 l-48,33 z")
    bez(e, 1.3, -40, -30, -34, -7, -39, 9, -41, 31, a=0.74)
    tr(-23, -21, 1, 1, pi / 2)
    embroider(0, 0, 4, 0.743)
    end()
    bez(a, 3, 1, -26, -6, -6, -3, 18, 2, 26)
    end()


def arm(x, y, X, Y, xx, yy, z=1, who=0, hand=1, grip=False, ang=None, side=1, point=False):
    sleeve(x, y, X, Y, xx, yy, z, who)
    if hand:
        r = atan2(yy - Y, xx - X)
        if ang is None:
            ang = r
        g = float(grip)
        if not g and not point:
            g = 0.05 + 0.032 * sin(t * 3.62 + who)
        palm(xx, yy, z * 0.87 * hand, ang, side, g, point)


def key(x, y, z, ang=0):
    tr(x, y, z, z, ang)
    brass = grad(-14, -10, 13, 28, "fff3b3", "be7d38", "f7c974", "99612e", "ffe292")
    for k, m in [("522e22", 1.5), (brass, 0)]:
        col(k)
        c.set_line_width(6.5 + 2 * m)
        c.arc(0, 0, 16.4, 0, pi * 2)
        c.stroke()
        line(k, 9 + m * 2, 0, 18, 0, 95, 18, 95, 18, 90)
        line(k, 8 + m * 2, 0, 72, 13, 72, 13, 77)
    line("fff7c8", 1.79, -2, 21, -2, 96, 18, 96)
    line("86491f", 1.36, 1.9, 22, 1.9, 64)
    for j in (24, 29):
        rec(-7, j, 14, 3, "704322")
        rec(-7, j, 14, 1.35, "ffe69b")
    col("fff2c1")
    c.set_line_width(2.06)
    c.arc(-0.5, -0.5, 17, pi * 0.8, pi * 1.62)
    c.stroke()
    end()
