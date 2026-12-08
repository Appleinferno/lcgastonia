"""Generate decorative topographic contour SVGs (images/contours-light.svg, images/contours-dark.svg).
Heightfield = a few Gaussian "peaks" (loosely evoking Crowders Mountain / Kings Pinnacle ridgelines)
plus gentle low-frequency undulation. Contours via marching squares, joined into polylines."""
import math, os, random
import numpy as np

random.seed(7)
W, H = 1600, 900
GX, GY = 320, 180            # grid resolution
xs = np.linspace(0, W, GX)
ys = np.linspace(0, H, GY)
X, Y = np.meshgrid(xs, ys)

peaks = [  # (cx, cy, sx, sy, height, rotation)
    (1150, 330, 260, 150, 1.00, 0.5),
    (1380, 520, 180, 120, 0.70, -0.3),
    (420, 640, 330, 190, 0.80, 0.2),
    (760, 180, 200, 130, 0.55, 0.9),
    (180, 220, 160, 110, 0.45, 0.0),
]
Z = np.zeros_like(X)
for cx, cy, sx, sy, h, rot in peaks:
    dx, dy = X - cx, Y - cy
    c, s = math.cos(rot), math.sin(rot)
    u, v = dx * c + dy * s, -dx * s + dy * c
    Z += h * np.exp(-((u / sx) ** 2 + (v / sy) ** 2))
for _ in range(6):
    fx, fy = random.uniform(0.002, 0.006), random.uniform(0.002, 0.006)
    ph1, ph2 = random.uniform(0, 6.28), random.uniform(0, 6.28)
    Z += 0.06 * np.sin(X * fx + ph1) * np.cos(Y * fy + ph2)

levels = np.linspace(Z.min() + 0.05, Z.max() - 0.02, 22)
dxg, dyg = xs[1] - xs[0], ys[1] - ys[0]


def interp(p1, p2, v1, v2, lv):
    t = (lv - v1) / (v2 - v1) if v2 != v1 else 0.5
    return (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))


def contour_segments(lv):
    segs = []
    for j in range(GY - 1):
        for i in range(GX - 1):
            v = [Z[j, i], Z[j, i + 1], Z[j + 1, i + 1], Z[j + 1, i]]
            idx = sum(1 << k for k in range(4) if v[k] > lv)
            if idx in (0, 15):
                continue
            p = [(xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1])]
            e = {
                0: interp(p[0], p[1], v[0], v[1], lv),
                1: interp(p[1], p[2], v[1], v[2], lv),
                2: interp(p[2], p[3], v[2], v[3], lv),
                3: interp(p[3], p[0], v[3], v[0], lv),
            }
            table = {1: [(3, 0)], 2: [(0, 1)], 3: [(3, 1)], 4: [(1, 2)], 5: [(3, 0), (1, 2)], 6: [(0, 2)],
                     7: [(3, 2)], 8: [(2, 3)], 9: [(0, 2)], 10: [(0, 1), (2, 3)], 11: [(1, 2)],
                     12: [(1, 3)], 13: [(0, 1)], 14: [(3, 0)]}
            for a, b in table[idx]:
                segs.append((e[a], e[b]))
    return segs


def join(segs):
    key = lambda pt: (round(pt[0], 2), round(pt[1], 2))
    adj = {}
    for k, (a, b) in enumerate(segs):
        adj.setdefault(key(a), []).append(k)
        adj.setdefault(key(b), []).append(k)
    used = [False] * len(segs)
    lines = []
    for k in range(len(segs)):
        if used[k]:
            continue
        used[k] = True
        line = [segs[k][0], segs[k][1]]
        for direction in (1, 0):
            while True:
                end = line[-1] if direction else line[0]
                nxt = None
                for m in adj.get(key(end), []):
                    if not used[m]:
                        nxt = m
                        break
                if nxt is None:
                    break
                used[nxt] = True
                a, b = segs[nxt]
                pt = b if key(a) == key(end) else a
                if direction:
                    line.append(pt)
                else:
                    line.insert(0, pt)
        lines.append(line)
    return lines


def simplify(line, step=3):
    if len(line) <= 4:
        return line
    return line[::step] + [line[-1]]


paths = []
for n, lv in enumerate(levels):
    for line in join(contour_segments(lv)):
        if len(line) < 6:
            continue
        pts = simplify(line)
        d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
        paths.append((d, n % 5 == 0))

out_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "gastonia-land-clearing", "images")
for name, color, op_minor, op_major in (("contours-light.svg", "#EFE8DA", 0.07, 0.13), ("contours-dark.svg", "#1F3A2B", 0.06, 0.11)):
    minor = "".join(f'<path d="{d}"/>' for d, major in paths if not major)
    major = "".join(f'<path d="{d}"/>' for d, major in paths if major)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" preserveAspectRatio="xMidYMid slice" fill="none" stroke="{color}" stroke-linejoin="round" stroke-linecap="round">'
           f'<g stroke-opacity="{op_minor}" stroke-width="1.2">{minor}</g>'
           f'<g stroke-opacity="{op_major}" stroke-width="1.8">{major}</g></svg>\n')
    with open(os.path.join(out_dir, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(svg)
    print(name, len(svg) // 1024, "KB")
