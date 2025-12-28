# standard library
import json
import yaml
import os

# custom libs
from use_enums import StatusEnum, MainMetricsEnum

class Tile():
    def __init__(self, training_path: str) -> None:
        config_path: str = os.path.join(training_path, 'config', 'config.json')
        metrics_path: str = os.path.join(training_path, 'evaluation', 'metrics.json')

        self.config: dict = self._read(config_path)
        self.metrics: dict = self._read(metrics_path)
        
        self.name: str = training_path.split('/')[-1]
        self.date: str = "No date"
        self.dataset: str = "Dataset not specified"
        self.training_path: str = training_path

        if self.metrics and "date" in self.metrics:
            self.date = self.metrics["date"]

        if self.config and "dataset" in self.config:
            self.dataset = self.config["dataset"]
        
        self.status = self._decide_status()


    def _read(self, filepath) -> dict:
        if os.path.exists(filepath):
            with open(filepath, 'r') as file:
                return json.load(file)
        
        yam_file = filepath.replace('.json', '.yaml')
        if os.path.exists(yam_file):
            with open(yam_file, 'r') as file:
                return yaml.load(file, Loader=yaml.FullLoader)
            
        print("File not found: {}".format(filepath))
        
        return {}
    
    def dump_tile_as_csv(self) -> str:
        data: str = f"{self.name},{self.date},{self.dataset}"
        
        config_string = ""
        config = ["batch_size", "epochs", "lr"]
        for c in config:
            config_string += "," + str(self.config.get(c, 0.00))
        
        metrics_string: str = ""
        metrics = [i.value for i in MainMetricsEnum]
        for m in metrics:
            metrics_string += "," + str(self.metrics.get(m, "0.00"))
        
        return data + config_string + metrics_string
    
    def _decide_status(self):
        """
        Given a tile, decide the color of the tile
        
        :param tile: Descripción
        :type tile: Tile
        """

        if self.config and self.metrics:
            return StatusEnum.SUCCESS
        elif self.config and not self.metrics:
            return StatusEnum.FAILURE
        else:
            return StatusEnum.UNKNOW
        