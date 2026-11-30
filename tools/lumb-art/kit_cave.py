"""Modular cave kit pieces for Blender, in Unity space (x east, y up, z north). Run through build_kit.py.

Panels share an identical edge profile (noise is damped to zero at the borders), so neighbours of any variant butt together without seams.
Wall faces +z with its base-plane origin at bottom centre; ceiling hangs below y=0; column origin is its base centre."""
import math
import random

from kit import _ring
from ucommon import Mesh, fbm, ridged, smooth

WALL_WIDTH = 6.0
WALL_HEIGHT = 4.0
WALL_BANDS = 5
PANEL_SIZE = 6.0


def terrace(t, soft=(0.55, 0.92)):
    k = math.floor(t)
    return k + smooth(soft[0], soft[1], t - k)


def _grid(mesh, nu, nv, point):
    grid = [[mesh.add(point(iu / nu, iv / nv)) for iu in range(nu + 1)] for iv in range(nv + 1)]
    mesh.rings(grid, closed=False)
    return grid


def _skirt(mesh, grid, offset):
    borders = [grid[0], grid[-1], [row[0] for row in grid], [row[-1] for row in grid]]
    for border in borders:
        low = [mesh.add(offset(mesh.v[i])) for i in border]
        mesh.rings([border, low], closed=False)


def _edge_damp(u, v, span=0.5):
    return smooth(0, span, min(u, 1 - u) * WALL_WIDTH) * smooth(0, span, min(v, 1 - v) * WALL_HEIGHT)


def wall_panel(variant, nu=40, nv=36):
    mesh = Mesh()

    def point(u, v):
        x = (u - 0.5) * WALL_WIDTH
        y = v * WALL_HEIGHT
        e = _edge_damp(u, v)
        t = v * WALL_BANDS + 0.3 * fbm(0.0, v * 2.0, 9.0) + 0.3 * e * fbm(x * 0.35 + variant * 5, v * 2.0, 3.0)
        z = 0.2 * terrace(t)
        z += e * (0.14 * fbm(x * 1.2, y * 1.2, variant) + 0.07 * max(0.0, ridged(x * 2.5, y * 2.5, variant + 4)))
        return (x, y, z)

    grid = _grid(mesh, nu, nv, point)
    _skirt(mesh, grid, lambda p: (p[0], p[1], -0.4))
    return mesh


def ceiling_panel(variant, n=32):
    mesh = Mesh()

    def point(u, v):
        x = (u - 0.5) * PANEL_SIZE
        z = (v - 0.5) * PANEL_SIZE
        e = smooth(0, 0.5, min(u, 1 - u, v, 1 - v) * PANEL_SIZE)
        h = 0.5 + fbm(x * 0.4, z * 0.4, variant)
        depth = e * (0.9 * terrace(h * 3, (0.5, 0.85)) / 3 + 0.2 * fbm(x * 1.5, z * 1.5, 5 + variant))
        return (x, -depth, z)

    grid = _grid(mesh, n, n, point)
    _skirt(mesh, grid, lambda p: (p[0], 0.4, p[2]))
    return mesh


def column(variant, sides=14, rings=26):
    """Height 4, radius about 0.5: flared foot and capital, banded shaft."""
    rng = random.Random(500 + variant)
    mesh = Mesh()
    bands = rng.randint(4, 7)
    rs = []
    for k in range(rings):
        t = k / (rings - 1)
        r = 0.5 * (1 + 0.45 * math.exp(-t * 9) + 0.4 * math.exp(-(1 - t) * 9)) * (0.88 + 0.1 * math.sin(t * math.pi * bands))
        rs.append(_ring(mesh, 0, t * 4.0, 0, r, sides, variant * 2.9, variant * 1.3, 0.04))
    mesh.rings(rs)
    bottom = mesh.add((0, 0, 0))
    top = mesh.add((0, 4.0, 0))
    for s in range(sides):
        mesh.tri(rs[0][(s + 1) % sides], rs[0][s], bottom)
        mesh.tri(rs[-1][s], rs[-1][(s + 1) % sides], top)
    return mesh
