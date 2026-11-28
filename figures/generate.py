"""Render the two worked examples with Pillow and a user-supplied font."""
from argparse import ArgumentParser
from itertools import permutations
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def follow(n, start, end, axes):
    point = start
    vertices, costs = [point], []
    for axis in axes:
        a, b = (point[i] for i in range(3) if i != axis)
        amount = end[axis] - point[axis]
        costs.append(amount * (min(a, b) if amount >= 0 else max(0, a + b - n)))
        point = tuple(end[axis] if i == axis else value for i, value in enumerate(point))
        vertices.append(point)
    return vertices, costs


def project(point):
    x, y, z = point
    return 255 + 40 * x - 36 * y, 393 - 38 * z + 11 * (x + y)


def draw_frame(font_path, title, case, n, p, x, paths, costs, active, summary):
    bg, white = "#101d2c", "#f1f6fa"
    muted, grid, accent, teal = "#a6bdd0", "#2e4559", "#f6c664", "#72e1d3"
    colors = ("#f6c664", "#81c4ff", "#ed92b6")
    image = Image.new("RGB", (960, 620), bg)
    draw = ImageDraw.Draw(image)

    def put(x, y, words, size=22, color=white):
        draw.text((x, y), words, font=ImageFont.truetype(font_path, size), fill=color)

    put(40, 28, title, 37)
    put(41, 81, case, 21, muted)
    draw.rounded_rectangle((498, 127, 918, 499), radius=18, fill="#192d40")
    for t in range(n + 1):
        draw.line([project((t, 0, 0)), project((t, n, 0))], fill=grid)
        draw.line([project((0, t, 0)), project((n, t, 0))], fill=grid)
    for axis, letter in enumerate("ijk"):
        end = tuple(5 if i == axis else 0 for i in range(3))
        pos = project(end)
        draw.line([project((0, 0, 0)), pos], fill=muted, width=2)
        put(pos[0] - 5, pos[1] + 5, letter, 19, muted)
    path = paths[active]
    for u, v in zip(path, path[1:]):
        axis = next((i for i in range(3) if u[i] != v[i]), 0)
        draw.line([project(u), project(v)], fill=colors[axis], width=7)
    for point, label, color, dy in [(p, "p", accent, 9), (x, "x", teal, -30)]:
        px, py = project(point)
        draw.ellipse((px - 6, py - 6, px + 6, py + 6), fill=color)
        put(px + 11, py + dy, label, 24, color)
    for index, (name, segments) in enumerate(costs):
        row = 147 + index * 52
        if index == active:
            draw.rounded_rectangle((510, row - 5, 905, row + 32), radius=8, fill="#29465c")
        put(524, row, name, 21, accent if index == active else white)
        put(700, row, " + ".join(map(str, segments)) + " = " + str(sum(segments)), 21)
    put(41, 549, summary, 27, teal)
    return image


def main():
    parser = ArgumentParser()
    parser.add_argument("--font", required=True)
    parser.add_argument("--output", type=Path, default=Path("figures/guide.gif"))
    args = parser.parse_args()
    frames, durations = [], []
    p, x = (1, 2, 3), (3, 3, 2)
    orders = list(permutations(range(3)))
    solutions = [follow(6, p, x, order) for order in orders]
    paths = [path for path, _ in solutions]
    costs = [(" → ".join("ijk"[i] for i in order), c) for order, (_, c) in zip(orders, solutions)]
    for idx in range(6):
        frames.append(draw_frame(args.font, "Six orders, six cost calculations",
                                 f"n = 6 • p = {p} • x = {x} • h = 0", 6, p, x, paths, costs, idx,
                                 "Minimum route cost = 5.  J(x) = min(6, 0 + 5) = 5." if idx == 5
                                 else "Each color follows a single coordinate axis."))
        durations.append(2700 if idx == 5 else 1200)

    p, x = (1, 1, 1), (2, 2, 3)
    block, block_cost = follow(5, p, x, (2, 0, 1))
    via_face = [p, (0, 1, 1), (0, 2, 1), (0, 2, 3), x]
    for idx in range(2):
        frames.append(draw_frame(args.font, "Why the ceiling matters",
                                 f"n = 5 • p = {p} • x = {x} • h = 0", 5, p, x,
                                 [block, via_face], [("Best axis order", block_cost), ("Via i = 0", [0, 0, 0, 4])],
                                 idx, "The ceiling M(x) is 4.  Both routes yield J(x) = 4." if idx else
                                 "The best path that uses each axis once costs 5."))
        durations.append(3200 if idx else 2400)
    frames[0].save(args.output, save_all=True, append_images=frames[1:], duration=durations,
                   loop=0, disposal=2, optimize=True)


if __name__ == "__main__":
    main()
