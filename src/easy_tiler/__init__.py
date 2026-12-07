from .colors import ColorConfig
from .grid import Grid
from .renderer import Renderer
from .tiles import (
    ArcTile,
    ArrowTile,
    CairoTile,
    CircleTile,
    CornerTile,
    DoughnutTile,
    PentagonTile,
    PetalTile,
    PuckTile,
    RectangleTile,
    RegularPolygonTile,
    RileyTile,
    SmithTile,
    SquareTile,
    TileBase,
    TileConfig,
    TriangleTile,
    TruchetTile,
)


def main() -> None:
    """Run the easy-tiler command."""
    from .cli import main as cli_main

    cli_main()


__all__ = [
    'ArcTile',
    'ArrowTile',
    'CairoTile',
    'CircleTile',
    'ColorConfig',
    'CornerTile',
    'DoughnutTile',
    'Grid',
    'PentagonTile',
    'PetalTile',
    'PuckTile',
    'RectangleTile',
    'RegularPolygonTile',
    'Renderer',
    'RileyTile',
    'SmithTile',
    'SquareTile',
    'TileBase',
    'TileConfig',
    'TriangleTile',
    'TruchetTile',
    'main',
]
