# Only the ellipses use short overlaps. An action continues up to the cut.
ellipses = (
    (65.64, 0.38),
    (73.66, 0.26),
    (97.93, 0.16),
    (113.54, 0.27),
    (123.7, 0.39),
    (130.8, 0.18),
    (139.35, 0.42),
    (158.8, 0.29),
    (185.73, 0.18),
    (194.92, 0.17),
    (231.88, 0.27),
    (271.27, 0.28),
    (288.84, 0.19),
    (292.35, 0.079),
    (293.17, 0.084),
    (305.36, 0.22),
    (311.47, 0.16),
    (325.65, 0.41),
    (331.41, 0.29),
    (339.18, 0.24),
)


def expose(instant):
    global t, beat, energy, shake
    t = instant
    beat, energy = music[min(round(t * 24), len(music) - 1)]
    grade()
    shake = 0
    tr()
    bg("212532")
    draw()
    end()


def photographed(f):
    global t, ton
    T = f / 24
    for cut, width in ellipses:
        if abs(T - cut) < width:
            u = (T - cut + width) / (2 * width)
            expose(cut - width * (1 - u) ** 2 - 0.00001)
            first = ton
            layer()
            expose(cut + width * u * u + 0.00001)
            m = s(0, 1, u)
            alpha(m)
            ton = tuple(mix(a, b, m) for a, b in zip(first, ton))
            t = T
            return
    # A short virtual shutter softens a rapid pencil stroke or a quick reach.
    spans = (
        (6.4, 13.48),
        (88.36, 90.12),
        (175, 176.72),
        (195.11, 195.66),
        (212.88, 215.72),
        (257, 262.95),
        (281, 284),
        (317, 322.82),
        (335.2, 337.7),
    )
    if any(a < T < b for a, b in spans) and abs(T - 261.47) > 0.03:
        expose(T - 0.0046)
        layer()
        expose(T + 0.0046)
        alpha(0.5)
        t = T
    else:
        expose(T)
