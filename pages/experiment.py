# python standard library
import os

# custom libs
from use_enums import *

# Third party packages
from nicegui import ui, app


@ui.page("/experiment/{exp}")
def icons(exp: str) -> None:
    def render_training_graph() -> None:
        """
            Render a graph about trainig bash
        """
        epochs: list[float] = []
        loss_l: list[float] = []
        
        with open(relative_training_path_, "r") as f:
            for i in f.readlines():
                epoch, loss = i.split(";")
                epochs.append(float(epoch))
                loss_l.append(float(loss))

        with ui.row().classes("w-full items-center justify-between no-wrap"):
            with ui.card().classes("w-full rounded-xl shadow-md border border-gray-200"):
                ui.label("Training loss").classes("text-lg font-semibold mb-2")
                ui.echart(
                    {
                        "xAxis": {"type": "category", "data": epochs, "name": "Epoch"},
                        "yAxis": {"type": "value", "name": "Loss"},
                        "series": [{
                            "type": "line",
                            "data": loss_l,
                            "smooth": True,
                            "lineStyle": {"color": "#1f77b4"},
                            "symbol": "circle",
                            "symbolSize": 6,    
                            }
                        ],
                    }
                )

    config: dict = app.storage.user["tile_detail_config"]
    metrics: dict = app.storage.user["tile_detail_metrics"]
    training_path: str = app.storage.user["tile_training_path"]

    ui.label(exp).classes("text-h3")
    with ui.grid(columns=2).classes("p-2 gap-2 w-full"):
        ui.label("Path: " + training_path).classes("text-xl font-bold text-blue")
        with ui.row().classes("w-full flex justify-end items-center"):
            ui.button(
                "Back",
                on_click=lambda: ui.navigate.back()
            ).classes("w-64")

    with ui.grid(columns=2).classes("p-2 gap-2 w-full"):
        with ui.card().classes("flex-1 p-4 rounded-xl shadow-md border border-gray-200"):
            ui.label("Configuration").classes("text-lg font-semibold mb-2")
            ui.json_editor(
                {
                    "content": {"json": config},
                    "context": {"readOnly": True},
                    "mainMenuBar": False,
                    "navigationBar": False,
                    "statusBar": False,
                    "mode": "view"
                }
            ).classes("w-full h-96")

        with ui.card().classes("flex-1 p-4 rounded-xl shadow-md border border-gray-200"):
            ui.label("Metrics").classes("text-lg font-semibold mb-2")
            ui.json_editor(
                {
                    "content": {"json": metrics},
                    "context": {"readOnly": True},
                    "mainMenuBar": False,
                    "navigationBar": False,
                    "statusBar": False,
                    "mode": "view"
                }
            ).classes("w-full h-96")
    
    relative_training_path_ = os.path.join(training_path, "training" ,"training_loss.txt")
    relative_image_training_path = os.path.join(training_path, "training" ,"training_loss.png")

    with ui.grid(columns=1).classes("p-2 gap-2 w-full"):
        if os.path.exists(relative_training_path_):
            render_training_graph()
        elif os.path.exists(relative_image_training_path):
            ui.image(relative_image_training_path)