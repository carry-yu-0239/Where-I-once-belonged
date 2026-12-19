ADDRESS = ("غزة، شارع الزيتون، بناية ١٧", 357, -85, 49)
LEVEL = ("الطابق ٢", -142, -85, 47)
TENT = ("مدرسة الأمل  ــ  الخيمة ٦", 356, 64, 56)


@cache
def track(lineinfo):
    # Extract graphite paths at double resolution from the shaped Arabic text.
    # Follow the ink through each group. Lift the point over counters and word spaces.
    st, X, Y, size = lineinfo
    mask, w, h = words(st, "Amiri-Regular.ttf", size)
    a = np.ndarray((mask.get_height(), mask.get_stride()), np.uint8, buffer=mask.get_data())[
        :, : mask.get_width()
    ]
    path = []
    for j in range(a.shape[1] - 1, 0, -1):
        ys = np.where(a[:, j] > 76)[0]
        if not len(ys):
            continue
        groups = np.split(ys, np.where(np.diff(ys) > 2)[0] + 1)
        center = max(groups, key=lambda g: min(9, len(g)) - 0.09 * abs(g.mean() / 2 - h * 0.58)).mean()
        y = Y + center * 0.5 - h / 2
        x = X - w + j * 0.5
        path.append((x, y))
    xx, yy = np.asarray(path).T
    yy = np.convolve(
        np.pad(yy, 5, mode="edge"), [0.03, 0.05, 0.07, 0.1, 0.15, 0.2, 0.15, 0.1, 0.07, 0.05, 0.03], "valid"
    )
    dx, dy = np.diff(xx), np.diff(yy)
    gap = np.nonzero(dx < -4)[0]
    dist = np.hypot(dx, dy * 0.72)
    dist += np.where(dx < -4, 4.5, 0)
    D = np.cumsum(np.r_[0, dist])
    return D / D[-1], xx, yy, gap, w


def trace(lineinfo, q):
    p, x, y, gap, w = track(lineinfo)
    q = clamp(q)
    for offset, mag in [(2, 0.013), (5, 0.007), (9, 0.003)]:
        q += mag * sin(q * offset * 2 * pi)
    q = clamp(q)
    X = float(np.interp(q, p, x))
    Y = float(np.interp(q, p, y))
    lift = 0
    for j in gap:
        if p[j] < q < p[j + 1]:
            lift = sin(pi * (q - p[j]) / (p[j + 1] - p[j]))
    Y -= lift * 8
    if q <= 0:
        inked = 0
    elif q >= 1:
        inked = 1
    else:
        inked = clamp((lineinfo[1] - X) / w)
    return X, Y, inked, lift


def mark_path(fix):
    # Two separate diagonal strikes. The new numeral has its own three peaks.
    track = [
        (-248, -93),
        (-282, -69),
        (-282, -97),
        (-248, -68),
        (-304, -109),
        (-301, -95),
        (-312, -92),
        (-314, -105),
        (-316, -91),
        (-325, -91),
        (-329, -104),
        (-322, -71),
    ]
    times = [0, 0.14, 0.23, 0.36, 0.57, 0.63, 0.70, 0.74, 0.78, 0.82, 0.87, 1]
    index = max(0, min(len(times) - 2, int(np.searchsorted(times, fix)) - 1))
    return track, index, between(track[index], track[index + 1], s(times[index], times[index + 1], fix))


def written(first, correct, second):
    if first > 0:
        ar(*ADDRESS, "2b3a45", reveal=trace(ADDRESS, first / 0.8)[2])
        ar(*LEVEL, "303949", reveal=trace(LEVEL, (first - 0.8) / 0.2)[2])
    if correct > 0:
        pts, part, pos = mark_path(correct)
        for j in range(part + 1):
            if j in [1, 3]:
                continue
            X, Y = pos if j == part else pts[j + 1]
            line("453337" if j < 3 else "253d4e", 2.4 if j < 3 else 3.3, *pts[j], X, Y)
    if second > 0:
        ar(*TENT, "273f4d", reveal=trace(TENT, second)[2])


def firstPen():
    elapsed = clamp((t - 0.35) / 8.91)
    first = elapsed - 0.043 * sin(elapsed * 2 * pi)
    fix = clamp((t - 10.81) / 1.46)
    if first < 0.8:
        u = first / 0.8
        x, y, k, h = trace(ADDRESS, u)
        p = trace(LEVEL, 0)
        h += bell(7.82, 0.19)
        if u > 0.966:
            v = s(0.966, 1, u)
            x = mix(x, p[0], v)
            y = mix(y, p[1], v) - 7 * sin(v * pi)
    else:
        x, y, k, h = trace(LEVEL, (first - 0.8) / 0.2)
    if t > 9.25:
        pause = windowed(9.25, 9.76, 10.44, 10.82)
        q = mark_path(fix)
        x, y = between((x, y), q[2], s(9.25, 10.8))
        x += 83 * pause
        y -= 112 * pause
        h += pause
        if fix > 0 and q[1] in (1, 3):
            r = sin(pi * ((fix - 0.14) / 0.09 if q[1] == 1 else (fix - 0.36) / 0.21))
            y -= r * 14
            h += r
        v = s(12.37, 13.65)
        x += 524 * v
        y += 427 * v - 97 * sin(pi * v)
        h += v
    return x, y, h, first, fix


def writehand(x, y, z=1, ang=-0.91, lift=0):
    # Local origin is the lead. Keep the tripod grip on the pencil as it rolls.
    tr(x, y, z, rot=ang + 0.91)
    tilt = 0.042 * sin(3 * t) - 0.12 * lift
    glow(128 + 11 * lift, 102 + 12 * lift, 240, "452038", 0.49 - 0.16 * lift, 95)
    glow(54, 18 + 12 * lift, 99, "5c2c28", 0.57 - 0.25 * lift, 26)
    if lift > 0:
        line("734132", 6, 1, 24 * lift, 61, -24 + 38 * lift, a=0.29)
    tr(185, 95, 1, rot=0.58 + tilt)
    rec(-11, -60, 542, 124, grad(0, -60, 0, 64, "ffbc81", "cf7148", "85342e"))
    rec(76, -79, 730, 163, grad(0, -79, 0, 84, "f27947", "bb4332", "662635", "451f2e"))
    tip(119, -60, 210, 83, 21, "6d2130", 0.47)
    tip(146, -24, 323, -67, 13, "ff9960", 0.64)
    tr(107, -62, 1, 1, pi / 2)
    embroider(0, 0, 5, 1.65)
    end()
    end()
    palmShape = "m223,50 c190,35,174,-14,151,-24 c129,-43,98,-78,75,-68 l51,-47 c31,-21,25,20,42,58 l93,85 c142,122,158,104,197,143 z"
    P(grad(120, -56, 98, 119, "ffcc8a", "f3a164", "c9623e", "a34c3d"), palmShape)
    # Little and ring fingers resting on the paper, then the supporting middle finger.
    for j, (X, Y, L) in enumerate([(94, 70, 37), (72, 47, 50), (51, 21, 58)]):
        tr(X, Y, 1, rot=0.18 + tilt)
        P(
            grad(0, -18, 0, 27, "f9b272", "cf714a", "984030"),
            "m-7,-14 c-29,-17,-31,6,-14,14 c10,25,34,23,41,7 l37,-17 z",
        )
        bez("8d3e34", 1.64, -22, 7, -13, 16, 9, 19, 23, 16)
        tip(-18, -8, 16, -7, 4, "ffd295", 0.59)
        nail(-11, 1, 1.57, 0.23)
        end()
    pencil(0, 0, 1.39, -0.91)
    tip(19, -29, 148, -191, 2.9, "fff2ac", 0.71)
    # Far side of index finger curves over the wood.
    tr(26, -35, 1, rot=tilt * 0.64)
    P(
        grad(11, -34, 61, 25, "ffd199", "f2a366", "ba553a"),
        "m3,7 c-6,-1,3,-22,15,-30 l47,-39 c12,-2,6,2,3,7 z",
    )
    P(
        grad(59, -42, 48, 19, "ffcf92", "ed9b63", "be5a40"),
        "m-2,8 c-9,-3,1,-23,15,-30 l51,-45 c66,-53,80,-46,91,-36 l141,10 c144,17,120,46,104,34 l61,-9 l29,-1 c23,18,10,19,-2,8",
    )
    bez("93372d", 1.73, -1, 10, 19, 22, 22, 2, 32, -1, 51, -4, 61, -9, 64, -7)
    nail(9, -1, 2.06, -1.14)
    tip(29, -35, 61, -44, 4.2, "ffe1a1")
    for i in range(2):
        bez("a84e37", 1.13, 56 + 6 * i, -31, 62 + 6 * i, -29, 65 + 6 * i, -23, 64 + 6 * i, -19)
    end()
    # Thumb overlaps the barrel and compresses against the pad.
    P(
        grad(96, -13, 71, 59, "ffd097", "ee9562", "b25039"),
        "m178,43 c147,26,137,7,104,3 l55,-11 c39,-14,18,-25,17,-9 c15,9,34,23,59,31 l91,60 c118,93,165,70,178,43",
    )
    bez("a84e3e", 1.66, 17, -9, 15, 10, 33, 23, 57, 30, 69, 35, 82, 49, 88, 54)
    nail(34, 1, 2.59, 0.69)
    tip(45, -9, 117, 13, 4.7, "ffde99", 0.72)
    for i in range(2):
        bez("b45940", 1.29, 75 + 5 * i, 12, 72 + 6 * i, 17, 71 + 6 * i, 22, 72 + 5 * i, 29)
    bez("a24a37", 1.24, 153, 91, 180, 82, 193, 63, 202, 39, a=0.54)
    end()


def nibhand(px, py, a, scale, shoulder, elbow, who=0, side=1, release=0):
    # Pencil tip to wrist transform for side views.
    grip = move((px, py), 42 * scale, a)
    wrist = move(grip, -side * 60 * scale, 0)
    wrist = (wrist[0] + release * (-side * 36), wrist[1] + 21 * scale - release * 18)
    arm(*shoulder, *elbow, *wrist, scale, who, hand=0)
    tr(*wrist, side * scale, scale, -0.19 * side)
    handbase()
    fingers(0.76 - 0.5 * release, 0.11, subset=(3, 2))
    end()
    pencil(px, py, scale, a)
    tr(*wrist, side * scale, scale, -0.19 * side)
    digit((39, 1), (61, 1), (74, 6 + 9 * release), 7.6, False)
    digit((38, -19), (62, -28 - 12 * release), (79, -13 - 5 * release), 8.18)
    digit((22, -6), (43, -3), (65, -11 + 15 * release), 9.7)
    end()


def pass_pencil():
    offer = s(279.04, 281.7)
    open_ = s(279.7, 281.21)
    take = s(281.67, 282.18)
    release = s(282.25, 282.69)
    retreat = s(282.68, 284.43)
    receive = s(282.83, 284.92)
    joined = bell(282.25, 0.39)
    z = 1.06
    a = -1.22 + 1.067 * s(279.24, 281.55) - 0.023 * joined - 0.97 * s(283.27, 284.91) + 0.013 * sin(3.11 * t)
    # For the first half Salma's grip is the pivot; roll the barrel around Maryam's fingers afterwards.
    S = (
        881 - 188 * offer - 9 * joined,
        466 - 65 * offer - 33 * sin(offer * pi) + 6 * joined + 2 * sin(t * 4),
    )
    M = move(S, -89 * z, a)
    M = between(M, (461, 490), receive)
    M = (M[0], M[1] - 32 * sin(receive * pi))
    tip0 = move(M, -47 * z, a)
    salma = between(S, (852, 524), retreat)
    maryam = between((446, 523 + 3 * sin(t * 2)), M, s(279.97, 281.79))

    def shaft():
        pencil(*tip0, z, a)

    def friend():
        pinch(
            salma,
            0.82,
            1,
            0.13 + 0.29 * offer - 0.57 * retreat,
            release - 0.75 * s(283.46, 284.69),
            (1012 - 91 * offer + 91 * retreat, 533 - 17 * offer + 18 * retreat),
            (989, 397),
            2,
            shaft,
        )

    pinch(
        maryam,
        0.86,
        -1,
        -0.12 - 0.21 * open_ + 0.18 * receive,
        0.36 + 0.64 * open_ - take,
        (305 + 56 * open_ - 37 * receive, 548 - 14 * open_ + 12 * receive),
        (287, 378),
        0,
        friend,
    )


def uncover():
    p = s(285.33, 287.68)
    v = s(284.69, 288.84)
    # The left hand draws the cover back by its lower corner.
    C = 1 - p
    book(627, 403, 0.88, -0.06, closed=C)
    key(143, 328, 1.18, 0.74)
    D = local((-493 + 965 * C, 207 - 68 * sin(p * pi)), (627, 403), 0.88, -0.06)
    D = between((D[0] - 153, D[1] + 43), D, s(284.5, 285.3))
    D = between(D, (-195, 731), s(287.68, 288.91))
    pinch(
        D,
        1.47,
        -1,
        -0.24 - 0.5 * sin(p * pi),
        1 - windowed(284.81, 285.35, 287.61, 288.07),
        (D[0] - 399, D[1] + 180),
        (-341, 1124),
        0,
        lambda: None,
    )
    writehand(1132 - 417 * v, 612 - 139 * v - 29 * sin(pi * v), 1.19, -0.94 + 0.056 * pulse(3), 0.8 - 0.4 * v)


def address_choice():
    # Keep the page, key and lamp in a single world space as the two gestures overlap.
    point = windowed(311.59, 314.22, 315.71, 317.72)
    tap = bell(314.47, 0.19) + 0.61 * bell(315.29, 0.23)
    focus = s(311.62, 316.62)
    start = 317.30
    v = clamp((t - start) / 4.67)
    trackleft = s(317.82, 322.52)
    out = s(320.06, 323.33)
    cam(
        678 + 81 * focus - 137 * trackleft,
        371 + 48 * focus - 32 * out,
        1.117 + 0.198 * focus - 0.288 * out,
        -0.014 + 0.021 * out,
    )
    desk()
    close = s(324.50, 325.58)
    book(634, 402, 0.94, -0.036, second=v, closed=close)
    key(146, 528, 1.13, 0.71)
    # The fingertip touches just below the old address, then leaves room for the lead.
    back = s(315.64, 317.52)
    A = (1227 - 207 * point + 157 * back, 38 + 230 * point + 17 * tap - 148 * back)
    arm(
        1643,
        -188,
        1382 - 116 * point,
        41 + 54 * point,
        *A,
        1.92,
        1,
        ang=2.38 - 0.2 * point + 0.027 * tap,
        grip=0.48 + 0.27 * point,
        point=True,
    )
    x, y, inked, h = trace(TENT, v)
    X, Y = local((x, y), (634, 402), 0.94, -0.036)
    ready = s(313.42, 317.3)
    lift = s(322.07, 323.77)
    hover = bell(316.68, 0.38)
    X += -143 * (1 - ready) + 524 * lift - 13 * hover
    Y += 365 * (1 - ready) + 369 * lift - 58 * sin(pi * lift) - 15 * hover
    slow = 0.02 * sin(t * 4) + 0.014 * sin(t * 8.3)
    writehand(
        X, Y, 1.14, -0.93 + slow + 0.023 * h - 0.073 * lift, clamp(h + 0.6 * hover + lift + (1 - ready))
    )
    # Left hand comes back from the lower edge; thumb stays on the turning corner.
    D = local((-493 + 965 * close, 207 - 68 * sin(close * pi)), (634, 402), 0.94, -0.036)
    D = between((-273, 734), D, s(323.24, 324.44))
    D = between(D, (873, 699), s(325.46, 326.05))
    pinch(
        D,
        1.47,
        -1,
        -0.24 - 0.5 * sin(close * pi),
        1 - windowed(324.09, 324.51, 325.48, 325.92),
        (D[0] - 399, D[1] + 180),
        (-341, 1124),
        0,
        lambda: None,
    )
    glow(824, 273, 559, "fff0bf", 0.21)
    grade(0.55 + 0.02 * focus, 0.15 + 0.14 * out)
