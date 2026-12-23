# Setup on Windows

For Windows 11 and Windows 10, on Intel, AMD and ARM laptops. Lectures 02.02 and 02.03 show every step.

## 1. Python 3.14

1. Open https://www.python.org/downloads/ and click **Download Python install manager**.
2. Open the downloaded file and click **Install**. The install manager opens its configuration helper in a terminal:
   - long paths: answer `y` (Windows asks for permission; click **Yes**);
   - add the commands directory to your PATH: answer `y`;
   - install the latest Python runtime: answer `n` (this course uses Python 3.14).
3. Open the **Terminal** app (Windows PowerShell on Windows 10) and run:

   ```
   py install 3.14-64
   ```

   `-64` asks for the 64-bit x64 build. Take it on an ARM laptop too: PyTorch has no Windows ARM build for Python 3.14, and x64 Python runs on Windows ARM.

## 2. uv

```
winget install --id=astral-sh.uv -e
```

Close the terminal, open a new one, and check it with `uv --version`. If winget asks you to accept its source agreements, type `Y`.

## 3. Git

```
winget install --id Git.Git -e --source winget
```

Open a new terminal, check it with `git --version`, then name the first branch of every new repository `main`:

```
git config --global init.defaultBranch main
```

## 4. VS Code

```
winget install --id Microsoft.VisualStudioCode -e
```

winget runs VS Code's installer with **Add to PATH** on. Or download it from https://code.visualstudio.com/ and install it with **Add to PATH** ticked. Open a new terminal and start it with `code`. Then, in VS Code's Extensions view, install **Python** and **Jupyter**, both published by Microsoft (02.03).

The first time you open a project folder, VS Code shows a bar at the top that says **Restricted Mode**. For the course's own projects, click **Manage**, and then **Trust**.

## 5. The project

Unzip this kit into `C:\MLCourse`, so that you have `C:\MLCourse\ml-workstation`, then follow 02.02. To set up a finished copy instead, open the folder in a terminal and run `uv sync`.
