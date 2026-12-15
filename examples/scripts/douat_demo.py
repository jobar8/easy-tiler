"""Demo script for testing the sequence factory."""

from pathlib import Path

from easy_tiler.factories import make_douat_factory
from easy_tiler.grid import Grid
from easy_tiler.io import save_png, save_svg

cwd = Path(__file__).parents[1]


def run_douat_demo():
    grid = Grid(12, 12, x_size=60, y_size=60)

    factory = make_douat_factory(
        tile_type='riley',
        side_length=0.8,
        tile_sequence=[55, 56],
        # tile_sequence=[0, 1, 2],
        sequence_length=4,
        # primary_color='blue',
        # primary_color='roll',
        # primary_color='sequence',
        primary_color='random',
        # primary_color=['red', 'orange', 'orange', 'pink'],
        # secondary_color='roll',
        secondary_color='white',
        # secondary_color=['yellow', 'green', 'pink', 'white'],
        palette='glasbey_light',
        # palette='Standard',
        num_colors=16,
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
