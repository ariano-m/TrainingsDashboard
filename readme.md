# My Trainings Dashboard

## Introduction

A simple dashboard is designed to visualize the results of many training runs of AI models. It is currently in an initial stage, with plans to add new features and enhancements over time.


## Installation

To set up the environment, follow these steps:

1. **Create and activate a virtual environment**:
   ```bash
   uv run python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   ```

2. **Install the required packages**:
   ```bash
   uv run pip install -r requirements.txt
   ```

## Running the Program

The program can be started by running the following command:

```bash
uv run ./main.py ./training_runs
```

Note: For demonstration purposes, create_fake_data.py is a script that generates typical training structures.

##### Training Run Structure

The project structure is as follows:

```
- run_1
   - config
      - config[.yaml/.json]
   - evaluation
      - metrics.json
   - training
      - training_loss.[csv/png]
```

- `config`: Contains any configuration files for the training runs.
- `evaluation`: Stores metrics generated during the training runs.
- `training`: Contains training loss data in either CSV or PNG format.

## Usage

1. **Navigate to the dashboard**:
   - Open a web browser and go to `http://localhost:8080`.
   - You should see a list of training runs, ordered by name by default.

2. **Filter and sort the runs**:
   - Use the dropdown menu to select the field by which you want to order the runs (e.g., Date, Dataset, Name, Accuracy, F1, Precision, Recall).
   - The list will be updated to reflect the new order.

3. **Export to CSV**:
   - Click the "Export to CSV" button to download a CSV file containing all training run details.

4. **View detailed information**:
   - Click on a training run to view its configuration and metrics.
   - Click on the back button to return to the main page.


## Screenshots
### Home page
![home page](./images/home.png)

### Selected training page
![selected experiment page](./images/experiment.png)


## Contributing
Feel free to contribute by adding new features, improving existing ones, or fixing bugs. Contributions are welcome!

## Acknowledgments

- The dashboard uses NiceGUI, a modern Python web framework for building responsive web applications.
- The code is written in a mixed paradigm of traditional programming and vibe coding using GPT4.5 and Qwen.
