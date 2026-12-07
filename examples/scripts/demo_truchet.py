"""Simple demo to render a grid of truchet tiles."""

import math
from pathlib import Path

from easy_tiler.factories import make_tile_factory
from easy_tiler.grid import Grid
from easy_tiler.io import save_png, save_svg

PI = math.pi
cwd = Path(__file__).parents[1]


def run_demo():
    grid = Grid(8, 6, x_size=80, y_size=80, x_shift=60, y_shift=0, x_skew=PI / 12, y_skew=0)
    # grid = Grid(28, 26, x_size=80, y_size=80, x_shift=40, y_shift=0, x_skew=PI / 12, y_skew=0)

    factory = make_tile_factory(
        tile_type='truchet',
        rotation_index='random',
        # rotation_index=0,
        flipped=False,
        primary_color='random',
        # primary_color=None,
        # primary_color=['blue', 'red', 'green', 'brown'],
        # secondary_color='beige',
        secondary_color=None,
        # palette='glasbey_category10',
        # palette='ColorsOfTheWind',
        # palette='harrypotter',
        palette='FridaKahlo',
        num_colors=5,
        gridlines=False,
        gridlines_color='black',
        stroke=True,
        stroke_color='black',
        use_seed=True,
    )
    png_path = cwd / 'images' / 'truchet_demo.png'
    svg_path = cwd / 'images' / 'truchet_demo.svg'
    save_png(str(png_path), grid, factory, scale=1, background_col='white')
    save_svg(str(svg_path), grid, factory)
    print(f'Wrote {png_path} and {svg_path}')


if __name__ == '__main__':
    run_demo()
