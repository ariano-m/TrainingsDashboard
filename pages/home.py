# python standard library
import random
import os

# custom libs
from use_enums import *
from tile import Tile

# Third party packages
from nicegui import ui, app


random.seed(42)

experiments_path = "./training_runs"

def order_tiles(tiles: list[Tile], field_order=OrderEnum.DATE) -> list[Tile]:
    """
    Order a list of tiles given a field order
    
    :param tiles: Descripción
    :type tiles: list[Tile]
    :param field_order: Descripción
    :return: Descripción
    :rtype: list[Tile]
    """

    if field_order == OrderEnum.DATE:
        return sorted(tiles, key=lambda tile: tile.date)
    elif field_order == OrderEnum.DATASET:
        return sorted(tiles, key=lambda tile: tile.dataset)
    elif field_order == OrderEnum.NAME:
        return sorted(tiles, key=lambda tile: tile.name)
    elif field_order == OrderEnum.ACCURACY:
        return sorted(tiles, key=lambda tile: tile.metrics.get(OrderEnum.ACCURACY.value, 0.0), reverse=True)
    elif field_order == OrderEnum.F1:
        return sorted(tiles, key=lambda tile: tile.metrics.get(OrderEnum.F1.value, 0.0), reverse=True)
    elif field_order == OrderEnum.PRECISION:
        return sorted(tiles, key=lambda tile: tile.metrics.get(OrderEnum.PRECISION.value, 0.0), reverse=True)
    elif field_order == OrderEnum.RECALL:
        return sorted(tiles, key=lambda tile: tile.metrics.get(OrderEnum.RECALL.value, 0.0), reverse=True)
    else:
        return sorted(tiles, key=lambda tile: tile.date)


def decide_color_results_tile(value):
    """
    Given a value, decide the color of the result
    
    :param value: Descripción
    """

    if value < 0.50:
        return MetricStatusEnum.CRITICAL
    elif value < 0.65:
        return MetricStatusEnum.LOW
    elif value < 0.75:
        return MetricStatusEnum.ACCEPTABLE
    elif value < 0.9:
        return MetricStatusEnum.GOOD
    else:
        return MetricStatusEnum.EXCELLENT
    

def store_tile(tile: Tile) -> None:
    """
        Store data about tile for extracting in different page
    
    :param tile: Descripción
    :type tile: Tile
    """
    app.storage.user["tile_detail_config"] = tile.config
    app.storage.user["tile_detail_metrics"] = tile.config
    app.storage.user["tile_detail_name"] = tile.name
    app.storage.user["tile_training_path"] = tile.training_path


def ui_tile(tile: Tile) -> None:
    """
        Create a tile given an instance of Tile
    
    :param tile: Descripción
    :type tile: Tile
    """

    with ui.card().classes(f"p-4 hover:shadow-xl transition-all border-l-4").style(
        "border-left-color: {}".format(tile.status.value)
    ):
        with ui.row().classes("w-full items-center justify-between no-wrap"):
            with ui.row().classes("items-center gap-2"):
                ui.icon("memory").classes("text-primary text-3xl")
                a = ui.link(tile.name[:20], f"/experiment/{tile.name}").classes("text-xl text-black-500")
                a.on("click", lambda e, t=tile: store_tile(t))
        
            ui.badge(tile.status.name, color=tile.status.value).classes("q-pa-sm font-bold")
        
        with ui.row().classes("items-center gap-2"):
            ui.badge(tile.date, color="purple").classes("font-bold")
            ui.badge(tile.dataset, color="blue").classes("font-bold")
        
        ui.separator()
        
        with ui.column().classes("bg-white rounded-lg gap-1 w-full"):
            if tile.config:    
                params: list[tuple] = [(i.value, i.name) for i in MainConfigEnum]
                for param, title in params:
                    ui.label(f"{title}").classes('text-gray-400 text-xs')
                    if param in tile.config:
                        ui.label(f"{tile.config[param]}").classes('font-semibold mb-1')
                    else:
                        ui.label(f"Not found").classes("font-semibold mb-1")
            else:
                ui.label("Config not found").classes("text-gray-500")

        ui.separator()

        with ui.row().classes("w-full items-center gap-4 justify-between"):
            if tile.metrics:
                metrics: list[str] = [i.value for i in MainMetricsEnum]
                for metric in metrics:
                    if metric in tile.metrics:
                        color_badge = decide_color_results_tile(tile.metrics[metric]).color
                        ui.badge(
                            f"{metric.upper()[:2]} {tile.metrics[metric]:.2f}", color=color_badge
                        ).props("outline").classes("border-gray-300 font-bold")       
            else:
                ui.label("Metrics not found").classes("text-red-500 font-bold")


def generate_tiles(trainings_path) -> list[Tile]:
    """
    Creates instances of Tile
    
    :param trainings_path: Descripción
    :return: Descripción
    :rtype: list[Tile]
    """
    tiles = []
    for training in os.listdir(trainings_path):
        realpath = os.path.join(trainings_path, training)
        if os.path.isdir(realpath):
            tiles.append(Tile(realpath))
    
    return tiles


@ui.page("/")
def main_page() -> None:
    """
        Main page
    """
    
    def render_tiles(tiles: list[Tile]) -> None:
        """
            Given a list of tiles, render them
        
        :param tiles: Descripción
        :type tiles: list[Tile]
        """
        for tile in tiles:
            ui_tile(tile)

    def on_change_order(e, tiles) -> None:
        """
            Given an event and a list of tiles, clear the tile container and render the tiles
        
        :param e: Descripción
        :param tiles: Descripción
        """
        tile_container.clear()
        tiles = order_tiles(tiles, OrderEnum[e.value])
        with tile_container:
            render_tiles(tiles)

    def dump_tiles_to_string(tiles: list[Tile]) -> str:
        """
            Given a list of Tiles, return a string
        
        :param tiles: Descripción
        :type tiles: list[Tile]
        :param filename: Descripción
        :type filename: str
        """
        content = [tile.dump_tile_as_csv() for tile in tiles]    
        return "\n".join(content)

    ui.page_title("MyTrainingDashboard")

    tiles = generate_tiles(experiments_path)
    tiles = order_tiles(tiles, OrderEnum.NAME)
        
    with ui.column().classes("w-full p-6 gap-6"):
        ui.label("My Training Dashboard").classes("text-6xl font-bold")
        ui.label("Source path: " + experiments_path).classes("text-xl font-bold text-blue")

        with ui.grid(columns=2).classes("p-2 gap-2 w-full"):
            ui.select(
                [i.name for i in OrderEnum],
                value=OrderEnum.NAME.name,
                label="Order by",
                on_change=lambda e: on_change_order(e, tiles)
            ).classes("w-64")

            with ui.row().classes("w-full flex justify-end items-center"):
                ui.button(
                    "Export to CSV",
                    on_click=lambda: ui.download.content(dump_tiles_to_string(tiles),"look_at_my_trainings.csv")
                ).classes("w-64")

        with ui.grid(columns=4).classes(
            "w-full gap-4 grid-cols-1 sm:grid-cols-2 lg:grid-cols-4"
        ) as tile_container:
            render_tiles(tiles)