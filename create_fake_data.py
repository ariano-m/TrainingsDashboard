# Python default packages
from datetime import datetime
import random
import json
import os


BASE_PATH = "training_runs"


def ensure_dirs(path):
    """
    Ensures that the specified directory exists. If it doesn't, it creates it.

    :param path: The path to the directory to ensure.
    :type path: str
    """
    os.makedirs(path, exist_ok=True)


def save_json(path, data):
    """
    Saves the given data in JSON format to the specified file.

    :param path: The path to the file where the data will be saved.
    :type path: str
    :param data: The data to be saved in JSON format.
    :type data: dict
    """
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)


def save_txt(path, data):
    """
    Saves the given data as plain text to the specified file.

    :param path: The path to the file where the data will be saved.
    :type path: str
    :param data: The data to be saved as plain text.
    :type data: str
    """
    with open(path, "w", encoding="utf-8") as f:
        f.write(data)


def random_float(a, b, decimals=4):
    """
    Generates a random floating-point number between 'a' and 'b' with the specified number of decimal places.

    :param a: The lower bound of the range.
    :type a: float
    :param b: The upper bound of the range.
    :type b: float
    :param decimals: The number of decimal places for the generated number.
    :type decimals: int
    :return: A random floating-point number.
    :rtype: float
    """
    return round(random.uniform(a, b), decimals)


def generate_config(model_type):
    """
    Generates a configuration dictionary for the specified model type.

    :param model_type: The type of model for which to generate the configuration.
    :type model_type: str
    :return: A configuration dictionary.
    :rtype: dict
    """
    common = {
        "model_type": model_type,
        "date": datetime.now().isoformat(),
        "epochs": random.choice([5, 10, 20, 50, 100, 150]),
        "batch_size": random.choice([8, 16, 32]),
        "lr": random_float(1e-4, 1e-2),
        "optimizer": random.choice(["adam", "sgd", "adamw"]),
        "dataset": random.choice(["COCO", "MNIST", "FashionMNIST", "CIFAR10", "CIFAR100"])
    }

    if model_type == "YOLO":
        common.update({
            "img_size": 640,
            "confidence_threshold": 0.25,
            "iou_threshold": 0.5,
            "backbone": random.choice(["yolov5s", "yolov8n"])
        })

    elif model_type == "MLP":
        common.update({
            "input_dim": 128,
            "hidden_layers": [64, 32],
            "activation": "relu",
            "output_dim": 10
        })

    elif model_type == "CNN":
        common.update({
            "input_shape": [224, 224, 3],
            "num_conv_layers": 4,
            "kernel_size": 3,
            "dropout": 0.5
        })

    return common


def generate_metrics(model_type):
    """
    Generates evaluation metrics for the specified model type.

    :param model_type: The type of model for which to generate the metrics.
    :type model_type: str
    :return: A dictionary containing evaluation metrics.
    :rtype: dict
    """
    base_metrics = {
        "date": datetime.now().date().strftime('%d-%m-%Y'),
        "accuracy": random_float(0.7, 0.99)
    }

    if model_type == "YOLO":
        base_metrics.update({
            "mAP@0.5": random_float(0.2, 0.95),
            "precision": random_float(0.1, 0.98),
            "recall": random_float(0.2, 0.97),
            "f1": random_float(0.2, 0.98)
        })

    else:
        base_metrics.update({
            "precision": random_float(0.3, 0.98),
            "recall": random_float(0.2, 0.98),
            "f1": random_float(0.2, 0.98)
        })

    return base_metrics


def generate_training(epochs) -> list[tuple[float, float]]:
    """
    Generates a list of training data points for the specified number of epochs.

    :param epochs: The number of training epochs.
    :type epochs: int
    :return: A list of tuples containing epoch numbers and loss values.
    :rtype: list[tuple[float, float]]
    """
    initial_loss = 2.0
    decay = 0.9
    noise_level = 0.05

    loss = initial_loss
    data: list[tuple[float, float]] = []

    for epoch in range(1, epochs + 1):
        loss = loss * decay + random.uniform(-noise_level, noise_level)
        loss = max(loss, 0)
        data.append((epoch, loss))

    return data


def generate_training_run(model_type, run_id):
    """
    Generates a simulated training run for the specified model type and run ID.

    :param model_type: The type of model for which to generate the training run.
    :type model_type: str
    :param run_id: The ID of the training run.
    :type run_id: int
    """
    training_path = os.path.join(BASE_PATH, f"{model_type.lower()}_run_{run_id:03d}")

    config_path = os.path.join(training_path, "config")
    metrics_path = os.path.join(training_path, "evaluation")
    training_path = os.path.join(training_path, "training")

    ensure_dirs(config_path)
    ensure_dirs(metrics_path)
    ensure_dirs(training_path)

    config = generate_config(model_type)
    metrics = generate_metrics(model_type)
    training = generate_training(config["epochs"])

    save_json(os.path.join(config_path, "config.json"), config)
    save_json(os.path.join(metrics_path, "metrics.json"), metrics)

    training_loss = "\n".join([f"{str(epoch)};{str(loss)}" for epoch, loss in training])
    save_txt(os.path.join(training_path, "training_loss.txt"), training_loss)


if __name__ == "__main__":
    random.seed(42)

    for model in ["YOLO", "MLP", "CNN"]:
        for run in range(1, 20):
            generate_training_run(model, run)
