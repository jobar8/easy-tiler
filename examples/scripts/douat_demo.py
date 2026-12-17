"""Demo script for testing the sequence factory."""

from pathlib import Path

import numpy as np

from easy_tiler.factories import make_douat_factory
from easy_tiler.grid import Grid
from easy_tiler.io import save_png, save_svg

cwd = Path(__file__).parents[1]


def run_douat_demo():
    grid = Grid(24, 24, x_size=60, y_size=60)

    factory = make_douat_factory(
        tile_type='truchet',
        side_length=0.8,
        # tile_sequence=[
        #     [77, 115, 207],
        #     [182, 217, 162],
        #     [213, 142, 233],
        #     [154, 217, 154],
        #     [116, 115, 51],
        #     [218, 217, 153],
        #     [141, 142, 206],
        #     [39, 40, 104],
        #     [205, 142, 205],
        #     [130, 217, 190],
        #     [225, 142, 245],
        #     [26, 40, 156],
        # ],
        tile_sequence=[2, 1, 2],
        # primary_color='blue',
        # primary_color='roll',
        primary_color='sequence',
        # primary_color='random',
        # primary_color=['red', 'orange', 'orange', 'pink'],
        # secondary_color='roll',
        secondary_color='white',
        # secondary_color=['yellow', 'green', 'pink', 'white'],
        palette='glasbey_light',
        # palette='Standard',
        num_colors=48,
        radius=1.5,
        inner_radius=0.15,
        gridlines=False,
        gridlines_color='black',
        stroke=False,
        stroke_color='black',
        use_seed=True,
    )
    png_path = cwd / 'images' / 'douat_demo.png'
    svg_path = cwd / 'images' / 'douat_demo.svg'
    save_png(str(png_path), grid, factory, scale=1)
    save_svg(str(svg_path), grid, factory)
    print(f'Wrote {png_path} and {svg_path}')


if __name__ == '__main__':
    run_douat_demo()
