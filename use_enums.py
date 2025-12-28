from enum import Enum

class StatusEnum(Enum):
    SUCCESS = "green"
    FAILURE = "red"
    UNKNOW = "orange"


class MetricStatusEnum(Enum):
    CRITICAL = ("Critical", "negative")
    LOW = ("Low", "warning")
    ACCEPTABLE = ("Acceptable", "orange")
    GOOD = ("Good", "positive")
    EXCELLENT = ("Excellent", "teal")

    @property
    def label(self) -> str:
        return self.value[0]

    @property
    def color(self) -> str:
        return self.value[1]


class OrderEnum(Enum):
    DATE = "date"
    DATASET = "dataset"
    NAME = "name"
    ACCURACY = "accuracy"
    PRECISION = "precision"
    RECALL = "recall"
    F1 = "f1"


class MainMetricsEnum(Enum):
    F1 = "f1"
    PRECISION = "precision"
    RECALL = "recall"
    ACCURACY = "accuracy"

class MainConfigEnum(Enum):
    BATCH_SIZE = "batch_size"
    EPOCHS = "epochs"
    LR = "lr"