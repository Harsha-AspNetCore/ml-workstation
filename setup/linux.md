# Setup on Linux

For Ubuntu and other current distributions, on x64 or ARM.

## 1. uv first

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Open a new terminal and check it with `uv --version`.

## 2. Python 3.14

python.org doesn't ship Linux builds, so let uv install Python 3.14 for you:

```
uv python install 3.14
```

Check it with `uv run --python 3.14 python --version`.

## 3. Git

On Ubuntu and Debian:

```
sudo apt update
sudo apt install git
```

On Fedora, `sudo dnf install git`. Check it with `git --version`, then name the first branch of every new repository `main`:

```
git config --global init.defaultBranch main
```

## 4. VS Code

Install it from https://code.visualstudio.com/ (a .deb or .rpm package, or Snap), then the **Python** and **Jupyter** extensions, both published by Microsoft (02.03).

The first time you open a project folder, VS Code shows a bar at the top that says **Restricted Mode**. For the course's own projects, click **Manage**, and then **Trust**.

## 5. The project

Unzip this kit into `~/MLCourse`, so that you have `~/MLCourse/ml-workstation`, then follow 02.02 in a terminal. To set up a finished copy instead, run `uv sync` in the folder.
