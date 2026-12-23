# ml-workstation

The workstation project of Section 2, "AI Workstation and Python for ML": Python 3.14 with uv, notebooks in VS Code, GPU checks for Google Colab and Kaggle, a Hugging Face sign-in, and the Python that ML libraries use.

## Setup

1. Install Python 3.14, uv, Git and VS Code with the notes for your computer: [Windows](setup/windows.md), [macOS](setup/macos.md) or [Linux](setup/linux.md).
2. In a terminal, inside this folder, run:

   ```
   uv sync
   ```

   It creates the project's `.venv` folder with the exact versions in `uv.lock`.
3. Open the folder in VS Code (File > Open Folder), open a notebook from `notebooks/`, and choose the `.venv` kernel (Select Kernel > Python Environments > .venv).
4. For the Hugging Face notebook, copy `.env.example` to `.env` and put your own read token after `HF_TOKEN=`. The `.env` file stays on your computer; Git ignores it.

## How to run

- Check the environment: `uv run python -c "import numpy; print(numpy.__version__)"`
- Run a notebook: open it in VS Code and click **Run All**.
- `notebooks/colab_gpu_check.ipynb` runs in Google Colab with a T4 GPU (02.04), and `notebooks/kaggle_gpu_check.ipynb` in Kaggle with two T4 GPUs (02.05).

## Data

`data/bike_rentals.csv` holds made-up daily bike rentals at one Denver station in June 2026, with each day's high temperature. It was made for this course and is free to use.
