"""Hand-built botanical line drawings for the homepage "Field Guide" cards.
Each function returns an inline <svg> (stroke = currentColor) so CSS controls color."""
import math


def _bez(p0, p1, p2, p3, t):
    u = 1 - t
    return (u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1])


def _tan(p0, p1, p2, p3, t, e=0.01):
    a, b = _bez(p0, p1, p2, p3, max(0, t - e)), _bez(p0, p1, p2, p3, min(1, t + e))
    return math.atan2(b[1] - a[1], b[0] - a[0])


def _line(x1, y1, x2, y2):
    return f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}"/>'


def _wrap(inner, label):
    return (f'<svg class="flora-card__art" viewBox="0 0 120 120" role="img" aria-label="{label}" fill="none" '
            f'stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round">{inner}</svg>')


def pine():
    P = [(16, 108), (40, 88), (62, 62), (100, 18)]
    out = [f'<path d="M{P[0][0]} {P[0][1]} C{P[1][0]} {P[1][1]} {P[2][0]} {P[2][1]} {P[3][0]} {P[3][1]}" stroke-width="2.2"/>']
    for t, L in ((0.3, 22), (0.46, 25), (0.62, 26), (0.78, 24), (0.94, 20)):
        x, y = _bez(*P, t)
        a = _tan(*P, t)
        for da in (-75, -52, -30, 30, 52, 75):
            r = math.radians(da)
            out.append(_line(x, y, x + L * math.cos(a + r), y + L * math.sin(a + r)))
    # cone hanging from the lower branch
    cx, cy = 30, 74
    out.append(f'<path d="M{cx} {cy - 22} L{cx} {cy - 14}"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="9" ry="14"/>')
    for k in range(-2, 3):
        yy = cy + k * 5.5
        out.append(f'<path d="M{cx - 7.5:.1f} {yy - 2:.1f} Q{cx} {yy + 3:.1f} {cx + 7.5:.1f} {yy - 2:.1f}"/>')
    return _wrap("".join(out), "Loblolly pine branch and cone")


def sweetgum():
    cx, cy = 56, 54
    tips = [(-90, 36), (-35, 36), (28, 32), (152, 32), (215, 36)]
    notches = [(-62, 15), (-4, 15), (90, 7), (184, 15), (242, 15)]
    pts = []
    for (ta, tr), (na, nr) in zip(tips, notches):
        pts.append((cx + tr * math.cos(math.radians(ta)), cy + tr * math.sin(math.radians(ta))))
        pts.append((cx + nr * math.cos(math.radians(na)), cy + nr * math.sin(math.radians(na))))
    d = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + " Z"
    out = [f'<path d="{d}" stroke-width="2"/>']
    for ta, tr in tips:
        out.append(_line(cx, cy, cx + (tr - 6) * math.cos(math.radians(ta)), cy + (tr - 6) * math.sin(math.radians(ta))))
    out.append(f'<path d="M{cx} {cy + 9} Q{cx - 2} {cy + 30} {cx + 6} {cy + 50}" stroke-width="2"/>')
    # gumball
    gx, gy, gr = 94, 94, 8
    out.append(f'<path d="M{gx} {gy - gr} Q{gx + 2} {gy - 20} {gx + 10} {gy - 28}"/>')
    out.append(f'<circle cx="{gx}" cy="{gy}" r="{gr}"/>')
    for k in range(14):
        a = math.radians(k * 360 / 14)
        out.append(_line(gx + gr * math.cos(a), gy + gr * math.sin(a), gx + (gr + 5) * math.cos(a), gy + (gr + 5) * math.sin(a)))
    return _wrap("".join(out), "Sweetgum leaf and gumball")


def cedar():
    P = [(58, 112), (56, 82), (64, 48), (58, 10)]
    out = [f'<path d="M{P[0][0]} {P[0][1]} C{P[1][0]} {P[1][1]} {P[2][0]} {P[2][1]} {P[3][0]} {P[3][1]}" stroke-width="2.2"/>']
    for i, t in enumerate((0.16, 0.3, 0.44, 0.58, 0.72, 0.86)):
        x, y = _bez(*P, t)
        a = _tan(*P, t)
        side = 1 if i % 2 == 0 else -1
        ba = a + side * math.radians(52)
        L = 30 - i * 2.5
        ex, ey = x + L * math.cos(ba), y + L * math.sin(ba)
        out.append(_line(x, y, ex, ey))
        for s in (0.35, 0.6, 0.85):
            sx, sy = x + L * s * math.cos(ba), y + L * s * math.sin(ba)
            for dd in (-1, 1):
                ta = ba + dd * math.radians(40)
                out.append(_line(sx, sy, sx + 6 * math.cos(ta), sy + 6 * math.sin(ta)))
    for bx, by in ((84, 70), (90, 76), (82, 80)):
        out.append(f'<circle cx="{bx}" cy="{by}" r="3.2"/>')
    return _wrap("".join(out), "Eastern red cedar sprig with berries")


def briar():
    P = [(12, 104), (26, 40), (78, 22), (106, 58)]
    out = [f'<path d="M{P[0][0]} {P[0][1]} C{P[1][0]} {P[1][1]} {P[2][0]} {P[2][1]} {P[3][0]} {P[3][1]}" stroke-width="2.4"/>']
    for i, t in enumerate((0.12, 0.24, 0.36, 0.5, 0.64, 0.78, 0.9)):
        x, y = _bez(*P, t)
        a = _tan(*P, t)
        side = 1 if i % 2 == 0 else -1
        n = a + side * math.radians(90)
        bx, by = x - 3.5 * math.cos(a), y - 3.5 * math.sin(a)
        tx, ty = x + 6 * math.cos(n) - 4 * math.cos(a), y + 6 * math.sin(n) - 4 * math.sin(a)
        out.append(f'<path d="M{x:.1f} {y:.1f} L{tx:.1f} {ty:.1f} L{bx:.1f} {by:.1f}"/>')
    # three-leaflet leaf off the cane
    lx, ly = _bez(*P, 0.42)
    out.append(_line(lx, ly, lx + 4, ly + 16))
    for ang, ln in ((-25, 16), (35, 16), (100, 14)):
        a = math.radians(ang + 60)
        ex, ey = lx + 4 + ln * math.cos(a), ly + 16 + ln * math.sin(a)
        mx, my = (lx + 4 + ex) / 2, (ly + 16 + ey) / 2
        rot = math.degrees(a)
        out.append(f'<ellipse cx="{mx:.1f}" cy="{my:.1f}" rx="{ln / 2:.1f}" ry="4.6" transform="rotate({rot:.0f} {mx:.1f} {my:.1f})"/>')
    # blackberry cluster hanging from the cane tip
    out.append(_line(106, 58, 104, 63))
    for bx, by in ((104, 66), (110, 70), (98, 71), (104, 74), (110, 78), (98, 79), (104, 82)):
        out.append(f'<circle cx="{bx}" cy="{by}" r="3.4"/>')
    return _wrap("".join(out), "Blackberry cane with thorns and berries")
