# Setup on macOS

For macOS 15 or later on Apple Silicon. On an Intel Mac, everything in Section 2 works too; the deep learning sections then run in Colab or Kaggle.

## 1. Python 3.14

1. Open https://www.python.org/downloads/ and the page of the latest Python 3.14 release.
2. Download the **macOS installer**, open it, and click **Continue**, **Agree** and **Install**.
3. When the Python 3.14 folder opens in Finder, double-click **Install Certificates.command**.
4. In the Terminal app, check it with `python3 --version`.

## 2. uv

```
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Open a new Terminal window and check it with `uv --version`.

## 3. Git

```
xcode-select --install
```

This installs Apple's command line tools, which include Git. Check it with `git --version`, then name the first branch of every new repository `main`:

```
git config --global init.defaultBranch main
```

## 4. VS Code

Download it from https://code.visualstudio.com/, move it to Applications, and install the **Python** and **Jupyter** extensions, both published by Microsoft (02.03). To start VS Code from the Terminal, run **Shell Command: Install 'code' command in PATH** from its Command Palette.

The first time you open a project folder, VS Code shows a bar at the top that says **Restricted Mode**. For the course's own projects, click **Manage**, and then **Trust**.

## 5. The project

Unzip this kit into `~/MLCourse`, so that you have `~/MLCourse/ml-workstation`, then follow 02.02 in the Terminal app. To set up a finished copy instead, run `uv sync` in the folder.
