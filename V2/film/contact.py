def clasp(L, R, scale, rot, grasp, pressure=0, spread=0):
    # R goes under the near hand. Its curled fingertips appear on the lower edge.
    G = grasp
    tr(*R, -scale, scale, rot)
    handbase()
    for i in (3, 2, 1, 0):
        X = [53, 54, 51, 46][i]
        Y = -18.6 + i * 12.6
        f = s(0.09 * i, 0.74 + 0.07 * i, G)
        b = (X + 27 - 6 * f, Y + (i - 1.4) * (1 - f) * (1.3 + spread * 2.6) + 4 * f)
        d = (b[0] + (23 - abs(i - 1) * 4) * (1 - 0.51 * f), b[1] + (i - 1.35) * 3 * (1 - f) + 11 * f)
        digit((X, Y), b, d, [6.9, 7.2, 6.43, 5.8][i], False, dark=True)
    digit((15, -12), (34, -31), (62, -42 + 19 * G), 9.6, False, True)
    P(
        grad(21, -36, 31, -7, "eca96b", "bd643e"),
        "m6,-17 c14,-20,32,-47,39,-39 c17,-24,43,-18,26,-4 c15,1,15,-14,6,-17",
        0.73,
    )
    if G > 0.08:
        k = s(0.08, 0.79, G)
        for i in range(4):
            X = 86 - i * 13
            digit((X - 14, 12), (X - 1, 17 + 14 * k), (X, 19 + 15 * k - i), 6.85 - 0.27 * i, False, True)
    bez("a65138", 1.2, 3, -13, 24, -4, 30, -8, 43, 13)
    bez("a65138", 1.1, 46, -16, 37, -6, 46, 11, 44, 18)
    end()
    tr(*L, scale, scale, rot)
    # The shadow cast by the near palm grows with contact.
    if G:
        glow(68, -4, 57, "622930", 0.72 * G, 39)
    for j in (3, 2, 1, 0):
        f = s(0.09 * (3 - j), 0.71 + 0.073 * (3 - j), G)
        y = -18 + j * 12.6
        K = (48 - j * 0.86, y)
        B = (K[0] + [29, 31, 27, 21][j] - 2 * f, y + (j - 1.45) * (1.57 + spread * 2.8) - 8 * f)
        D = (
            B[0] + [24, 26, 24, 21][j] - 9 * f - pressure * 2,
            B[1] + (1 - f) * (j - 1.42) * 2.7 + f * (9 - 1.3 * j) + pressure * 2,
        )
        digit(K, B, D, [7.18, 7.36, 6.81, 6.06][j], True)
    P(
        grad(12, -22, 27, 26, "ffca8b", "ee965b", "cf6c46", "a04936"),
        "m-12,-15 c16,-16,25,-30,53,-25 l58,-11 l58,13 c43,32,17,26,-12,18",
    )
    tip(0, -14, 42, -22, 3.2, "ffdda2", 0.57)
    tip(7, 12, 49, 20, 3, "a1422a", 0.48)
    for i in range(3):
        tip(8, -3 + i * 2, 52, -14 + i * 13, 2.6, "ffd39d", 0.5)
    end()
    # Salma answers the squeeze a few frames later.
    tr(*R, -scale, scale, rot)
    for i in (0, 1, 2, 3):
        f = s(0.38 + 0.06 * i, 0.84 + 0.08 * i, G)
        if f > 0.003:
            X = 86 - i * 13.3
            tr(X, 25 + (9 - i) * f, 0.1 + 0.9 * f, 0.18 + 0.82 * f, -0.18 + 0.048 * i)
            digit((0, 0), (2, -8), (2, -17 + 1.15 * i - pressure * (3 - i * 0.26)), 6.58 - i * 0.28, True)
            end()
    end()
    tr(*L, scale, scale, rot)
    f = s(0.24, 1, G)
    digit((16, -10), (40, -30 - 4 * G), (65 + 4 * f, -45 + 17 * f + 2 * pressure), 9.5, True)
    P(
        grad(28, -29, 20, -5, "ffc187", "eb905d"),
        "m0,-15 c11,-14,18,-31,38,-35 l42,-26 c33,-15,28,-1,16,-1 l4,-4 z",
    )
    bez("ac5239", 1.48, 11, -4, 31, -1, 30, -20, 47, -22)
    end()


def linked(A, B, C, D, center, z, angle, who1=0, who2=2, firm=0.5):
    l = local((-55, 4), center, z, angle)
    r = local((55, -5), center, z, angle)
    arm(*A, *B, *l, z * 1.09, who1, hand=0)
    arm(*C, *D, *r, z * 1.12, who2, hand=0)
    clasp(l, r, z, angle, 1, firm)


def reach_scene():
    global shake
    reach = s(205.18, 209.41)
    look = s(205.62, 206.01)
    enter = s(209.06, 213.32)
    extend = s(211.18, 213.91)
    touch = s(213.85, 214.93)
    close = s(213.69, 215.41)
    squeeze = bell(215.78, 0.36) + 0.75 * bell(217.37, 0.45)
    high = s(215.39, 217.64)
    wide = s(217.42, 220.24)
    sway = sin(1.62 * t)
    focus = s(207.42, 214.71)
    # One move from the child's face down both arms and back up to the shared glance.
    cx = 417 + 231 * s(206.05, 212.26) + 42 * wide
    cy = 332 + 153 * s(206.27, 213.44) - 37 * high - 139 * s(217.62, 221.02)
    zoom = 1.78 - 0.38 * reach + 2.17 * s(210.52, 215.11) - 2.28 * wide + 0.17 * s(220.13, 223.62)
    cam(cx, cy, zoom, -0.05 + 0.078 * focus - 0.044 * wide)
    farroom(0.12 + 0.064 * focus + 0.15 * s(221.5, 223.63))
    satchel(1056, 509, 0.67, 1, 1)
    book(911, 660, 0.18, 0.13, closed=1)
    X = 311 + 66 * reach + 21 * extend - 14 * high
    Y = 277 + 54 * reach - 44 * high + 6 * breathing(0)
    xf = 1280 - 356 * enter
    yf = 286 + 34 * enter - 38 * high + 6 * breathing(2)
    gazeUp = s(218.45, 220.78)
    body(
        X,
        Y,
        1.08,
        1,
        -0.21 + 0.45 * reach + 0.083 * extend - 0.51 * gazeUp,
        1.21,
        (0.82, -0.33 + 1.19 * look - 1.37 * gazeUp),
        0.04,
        -0.52,
        0,
        0.31 + 0.12 * sin(7 * t),
        0.37,
    )
    body(
        xf,
        yf,
        1.08,
        -1,
        0.22 + 0.17 * reach - 0.57 * s(219.44, 222.2),
        1.1,
        (0.83, 0.76 - 1.36 * s(219.43, 222.34)),
        0.09,
        -0.52,
        2,
        0.21,
    )
    # The fingertips slow, pause, touch, then roll inward in sequence.
    hinge = (649 + 5 * sway - 8 * squeeze, 486 - 36 * high + 9 * squeeze + 3 * sin(3 * t))
    a = -0.14 - 0.07 * high + 0.044 * squeeze
    L = local((-54 - 44 * (1 - touch), 5), hinge, 1.08, a)
    R = local((54 + 44 * (1 - touch), -5), hinge, 1.08, a)
    L = between((443 + 60 * reach, 343 + 128 * reach + 19 * sin(t * 3)), L, extend)
    R = between((1272 - 435 * enter, 487 + 16 * sin(t * 2.2)), R, extend)
    leftel = (336 + 79 * reach + 62 * extend, 557 + 26 * extend + 7 * sway - 35 * high)
    rightel = (xf - 82, 549 + 5 * sin(3 * t) - 52 * high)
    arm(X - 46, Y + 151, *leftel, *L, 1.06, 0, hand=0)
    arm(xf + 54, yf + 152, *rightel, *R, 1.06, 2, hand=0)
    clasp(L, R, 1.08, a, close, squeeze, 1 - close)
    glow(722, 184, 460, "f8c176", 0.37 + 0.2 * high)
    grade(0.44, 0.49 - 0.057 * high, 0.024 * beat)


# The pivot is the point on the bow where the two fingertips actually meet.
def hanging_key(pivot, k, theta):
    center = move(pivot, 16 * k, theta + pi / 2)
    key(*center, k, theta)
    return center


def pinch(pivot, k, dir, rot, opening, elbow, shoulder, who, brass, secondPass=True):
    # Wrist and pinch pads are evaluated from the same two-dimensional constraint.
    P0 = pivot

    def place(x, y):
        return local((x * dir, y), P0, k, rot)

    wx, wy = place(108, -6)
    arm(*shoulder, *elbow, wx, wy, 1.09 * k, who, hand=0)
    tr(*P0, k * dir, k, rot)
    skin = grad(66, -36, 61, 24, "ffd294", "ef9f69", "c86546", "944032")
    P(skin, "m123,-21 c92,-17,73,-39,51,-32 c38,-30,18,7,29,18 c46,42,81,22,102,11 l125,10 z")
    tip(53, -24, 111, -18, 6, "ffcd8a", 0.75)
    # Middle, ring and little fingers rest in a relaxed curl.
    for j in [2, 1, 0]:
        C = opening * 5
        A = (76 + j * 6, -6 + j * 7)
        B = (40 + j * 6 - C, 1 + j * 8)
        D = (34 + j * 7 - C, 21 + j * 5)
        digit(A, B, D, 7.6 - j * 0.61, False, True)
        bez("ffc08a", 1.5, B[0], B[1] - 4, B[0] + 7, B[1] - 8, A[0] - 9, A[1] - 5, A[0], A[1] - 5, a=0.72)
    # Index passes behind the ring.
    lift = opening * 12
    digit((60, -21), (24 - lift * 0.34, -28 - lift), (1, -3 - lift), 8.32, False)
    tip(25, -35 - lift, 57, -23, 3.6, "ffdf9f", 0.82)
    P(
        grad(67, -30, 63, -3, "ffcf91", "ed9561", "c36743"),
        "m44,-32 c87,-33,90,-14,110,-19 l105,0 c71,-8,54,-9,42,-17 z",
        0.77,
    )
    end()
    brass()
    tr(*P0, k * dir, k, rot)
    # Opposing thumb rolls up onto the bow.
    Y = opening * 16
    glow(21, 7 + Y, 34, "6f2822", 0.46, 12)
    P(
        grad(80, -7, 61, 30, "f8ad70", "d4754d", "ab503b"),
        "m98,8 c69,-8,54,-1,36,-1 c27,4,28,18,39,25 c14,34,81,23,98,8",
    )
    digit((59, 10), (27, 11 + Y * 0.72), (1, 2 + Y), 10.1)
    P(grad(59, 6, 57, 21, "f1a267", "bd623e"), "m33,1 c55,-6,69,1,89,8 c70,24,50,21,34,21 z", 0.82)
    bez("963f32", 1.26, 16, 17 + Y, 39, 21 + Y * 0.81, 57, 27, 86, 13, a=0.63)
    end()


def tentkey():
    u = t - 158.8
    v = s(159.04, 164.9)
    raiseup = s(159.06, 161.02)
    lower = s(163.06, 165.17)
    x = 589 + 57 * raiseup + 21 * v - 24 * lower
    y = 579 - 263 * raiseup + 126 * lower + 4 * sin(2.7 * t) - 7 * bell(160.9, 0.24)
    focus = windowed(159.8, 162.59, 163.22, 165.22)
    cam(
        472 + 143 * focus + 43 * v,
        331 + 39 * focus + 23 * lower,
        1.22 + 0.92 * focus + 0.16 * v,
        -0.013 + 0.024 * v,
    )
    shelter(0.72 - 0.68 * v)
    body(272, 284, 1.33, 1, 0.085 + 0.19 * v, 1, (0.85, 0.41), 0.12, -0.45)
    # Angular follow-through dies away. A second small impulse follows the wrist down.
    angle = (
        0.47 * exp(-0.89 * u) * sin(u * 5.8)
        + 0.244 * bell(160.92, 0.63) * sin(5.6 * u)
        + 0.136 * bell(163.91, 0.77) * sin(6.1 * u)
    )
    pinch(
        (x, y),
        1.19,
        -1,
        -0.54 + 0.13 * lower,
        0.02,
        (340 + 46 * raiseup, 587 - 57 * raiseup + 9 * lower),
        (208, 482),
        0,
        lambda: hanging_key((x, y), 1.55, angle),
    )
    glow(744, 171, 477, "fff0cf", 0.23)
    grade(0.62, 0.13)


def childPalm(opened):
    arm(-243, 86, -114, 22, 0, 0, 0.99, 0, hand=0)
    P(
        grad(0, -29, 9, 31, "ffcd8a", "eea06a", "d27952", "9f4b3b"),
        "m-8,-16 c16,-15,27,-30,55,-26 c66,-22,65,-7,58,21 c38,37,14,22,-8,17 z",
    )
    # Thenar and hypothenar pads, three fine palmar creases.
    glow(18, -9, 21, "ffe3a3", 0.75, 13)
    glow(38, 18, 24, "ffae79", 0.64, 9)
    bez("9c4436", 0.88, 6, 14, 31, 17, 26, -11, 44, -16, a=0.72)
    bez("ad4f3a", 0.96, 51, -14, 43, -7, 49, 7, 37, 15, a=0.73)
    bez("b8543b", 0.82, 32, -11, 36, -1, 31, 8, 25, 10, a=0.62)
    tip(11, 15, 30, 8, 1.5, "ffe0a5", 0.72)
    for j in [3, 2, 1, 0]:
        e = s(0.068 * (3 - j), 0.79 + 0.07 * (3 - j), opened)
        X = [50, 53, 51, 45][j]
        Y = [-19, -6.2, 6.69, 18.5][j]
        x2 = X + [22, 24, 22, 18][j] * (0.56 + 0.44 * e)
        y2 = Y + (j - 1.1) * 3 * e
        x3 = x2 + [22, 25, 22, 18][j] * s(0.59, 1, e)
        y3 = y2 + (j - 1.18) * 3.6 * e
        digit((X - 1, Y), (x2, y2), (x3, y3), [6.85, 7.02, 6.68, 5.98][j], False, False)
        if e > 0.25:
            bez("a85441", 0.79, x2 + 4, y2 - 4, x2, y2 - 3, x2, y2 + 1, x2 + 2, y2 + 4, a=0.86 * e)
            line("9c4c37", 0.67, x3 - 8, y3 - 3, x3 - 8, y3 + 2, a=e * 0.46)


def uncoil(opened):
    for j in [3, 2, 1, 0]:
        e = s(0.068 * (3 - j), 0.79 + 0.07 * (3 - j), opened)
        X = [50, 53, 51, 45][j]
        Y = [-19, -6.2, 6.69, 18.5][j]
        # Foreshortening at the middle knuckle. The pads rotate out of view.
        if e < 0.84:
            B = (X + 12 + 13 * e, Y - 1.9 + 3 * (j - 1) * e)
            D = (X - 18 + 53 * e, Y - 2 + 5 * (j - 1) * e)
            layer()
            digit(B, between(B, D, 0.45), D, [6.85, 7.02, 6.68, 5.98][j], False)
            if e < 0.57:
                tr(*D, 1.08 * (1 - 0.52 * e), 1.02, rot=pi)
                nail(-2, 0.6, 1.05, 0)
                end()
            alpha(1 - s(0.48, 0.8, e))
    v = s(0, 0.83, opened)
    A = (13, -12)
    B = (23 + 7 * v, -19 - 13 * v)
    D = (44 + 13 * v, -4 - 45 * v)
    digit(A, B, D, 8.3, False)
    if v < 0.8:
        layer()
        nail(*D, 1.06, atan2(D[1] - B[1], D[0] - B[0]))
        alpha(1 - s(0.25, 0.8, v))
    P(
        grad(20, -24, 18, -5, "ffd28e", "df8256"),
        "m1,-14 c17,-15,18,-29,26,-27 c31,-19,41,-13,32,-7 c33,-8,14,14,4,6 z",
        0.88,
    )
    bez("ad513b", 0.8, 5, 7, 19, 10, 29, -8, 27, -15)


def transfer_location():
    lift = s(259.38, 261.56)
    ease = s(260.64, 261.68)
    root = (364 + 9 * sin(2.15 * t) - 38 * lift, 473 + 6 * breathing(0) + 61 * lift)
    z = 3.96
    ang = -0.27 + 0.05 * s(255.71, 258.3) + 0.041 * lift
    rest = local((29, 1), root, z, ang)
    initial = ang - 1.51
    anchor = move(rest, -16 * 1.99, initial + pi / 2)
    # The key turns about the pinch, never about its bounding box.
    R = between(anchor, (636, 239), lift)
    R = (R[0] + 38 * sin(pi * lift), R[1] - 52 * sin(pi * lift))
    theta = (
        initial * (1 - s(259.36, 260.66))
        + 0.22 * bell(260.56, 0.35)
        - 0.14 * bell(261.02, 0.27)
        + 0.064 * ease
    )
    return root, z, ang, rest, initial, R, theta


def keymemory():
    v = s(255.68, 261.47)
    op = s(256.33, 258.53)
    lower = s(257.35, 259.08)
    grip = s(258.48, 259.5)
    root, z, ang, rest, initial, R, theta = transfer_location()
    cam(
        565 + 56 * v,
        419 - 24 * v - 46 * s(259.4, 261.61),
        1.29 + 0.16 * s(255.7, 258.66) - 0.19 * s(259.6, 261.46),
        -0.017 + 0.017 * v,
    )
    wreck()
    rec(-340, -233, 2278, 1301, "3a3540", 0.49)
    tr(*root, z, rot=ang)
    childPalm(op)
    end()
    tr(*rest, 1.99, rot=initial)
    col("bb433a", 0.71)
    c.set_line_width(4.3)
    c.arc(0, 0, 16, 0, 2 * pi)
    c.stroke()
    line("ac392f", 6.5, 0, 17, 0, 88, 17, 88, a=0.72)
    line("cb4935", 4, 0, 70, 13, 70, a=0.86)
    bez("fbb379", 1.2, -17, -3, -20, 14, -6, 20, 11, 15)
    end()
    glow(rest[0] + 57, rest[1] + 3, 129, "af3927", 0.37, 49)

    def metal():
        if grip < 1:
            glow(rest[0] + 79, rest[1] - 8, 141, "5f2c29", 0.4 * (1 - grip), 34)
        hanging_key(R, 1.99, theta)
        tr(*root, z, rot=ang)
        uncoil(op)
        end()

    P0 = between((836, 13), R, lower)
    P0 = (P0[0] - 35 * sin(pi * lower), P0[1] - 19 * sin(pi * lower))
    pinch(P0, 3.08, 1, -0.81 + 0.66 * s(259.44, 261.48), 1 - grip, (1265, 44), (1784, -199), 1, metal)
    glow(648, 359, 497, "ffcf8e", 0.24)


def pocket():
    v = s(261.47, 262.93)
    arrive = s(261.47, 262.71)
    release = s(262.57, 262.83)
    back = s(262.76, 263.38)
    cam(623, 349 + 123 * v, 1.26 + 0.075 * v)
    wreck()
    body(455, -351, 3.2, 1)
    R = (636 - 66 * arrive + 16 * sin(pi * v), 239 + 271 * arrive)
    P0 = (R[0] + 226 * back, R[1] - 159 * back)
    pinch(
        P0,
        3.08,
        1,
        -0.15 - 0.01 * v,
        release,
        (1254, 85 + 125 * v),
        (1684, -92),
        1,
        lambda: hanging_key((R[0], R[1] + 99 * release), 1.99, 0.063 + 0.18 * sin(2 * pi * v)),
    )
    # Fabric yields under the hand, then springs back as the key slips in.
    dip = 17 * windowed(262, 262.74, 262.92, 263.43)
    tr(0, dip + 97)
    poly(grad(411, 387, 648, 612, "cc5038", "6c2432"), 349, 388, 782, 345, 803, 631, 406, 725)
    tr(389, 422, 1, 1, -0.098)
    embroider(0, 0, 11, 1.84)
    end()
    bez("f4aa64", 5, 351, 388, 482, 370 + dip, 703, 364, 782, 344)
    for j in range(4):
        tip(573 + j * 51, 413, 508 + j * 87, 627, 16, "572335", 0.49)
    end()
