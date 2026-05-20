# Project Quick Reference

## 🐍 Python virtual environment

### Create the venv

```powershell
python -m venv .venv
```

- Keeps packages isolated from the global Python install
- Creates a private Python interpreter in `.venv`
- Installs packages into `.venv\Lib\site-packages`
- Makes the environment specific to this project only

### Important Lines
```powershell
Set-Location .\py-proj
. .\.venv\Scripts\Activate.ps1 # Set up venv

pip install <package-name> # Install Packages
python -m pip install <package-name> # I have to use this because pip is not on path idk why
python test.py # Run file

deactivate # Turn off venv for now (NOT deleting it)
```

## ⚡ Quick helper script

```powershell
. .\venv.ps1 open # Starts venv
. .\venv.ps1 close # Closes venv

.\venv.ps1 open # Starts venv, also works... without first dot? idk
```

> Note: the leading `.` is required to load the helper into the current shell.

## �💡 Notes
- You do not need to close the venv for Git commands like `git status` or `git commit`
- Keep `.venv/` out of Git by adding it to `.gitignore`
- VS Code can usually detect `.venv` automatically when you open the workspace
