# Project Quick Reference

## 🐍 Python virtual environment

### Create the venv

```powershell
python -m venv .venv # Creates a new python install with its own packages folder
```

- Keeps packages isolated from the global Python install
- Creates a private Python interpreter in `.venv`
- Installs packages into `.venv\Lib\site-packages`
- Makes the environment specific to this project only

### Important Lines
```powershell
Set-Location .\proj-template
# same as cd proj-template

. .\.venv\Scripts\Activate.ps1 # Set up venv (Changes terminal PATH to point to .venv)

pip install <package-name> # Install Packages
python -m pip install <package-name> # I have to use this because pip is not on path idk why
python test.py # Run file

deactivate # Turn off venv for now (restores PATH back to global Python, NOT deleting it)
```

## ⚡ Quick helper script

```powershell
. .\venv.ps1 open # Starts venv
. .\venv.ps1 close # Closes venv

.\venv.ps1 open # Starts venv, also works... without first dot? idk
```

> Note: the leading `.` is required to load the helper into the current shell.

## � requirements.txt

A simple list of all Python packages your project needs. Goes in the **root of `proj-template`**.

#### Pip Freeze Method

**When you install a package:**
This writes all installed packages and versions to `requirements.txt`.
```powershell
pip install <package-name>
pip freeze > requirements.txt
```

When you (or someone else) clone the project:
```powershell
. .\.venv\Scripts\Activate.ps1 # Remember I made my own custom script for this bit
pip install -r requirements.txt
```

This installs **all** packages listed in the file into the venv.

### Manual approach (if pip freeze doesn't work)

Edit `requirements.txt` by hand:
```
requests==2.31.0
numpy==1.24.3
flask==3.0.0
```

Then install:
```powershell
pip install -r requirements.txt
```

### Best practice
- Run `pip freeze > requirements.txt` after installing any new package
- Commit `requirements.txt` to Git
- Do NOT commit `.venv/` to Git

## gitignore

venv comes with its own gitignore. This one is less optimal try to use a gitignore in the root of the project folder.
This gitignore file should hide the venv, credentials, API keys etc etc. 

## Remote Repository Github

```powershell
git remote add origin https://github.com/ArnavKothekar/project-template.git
# Connects local repo to remote repo on github, origin is nickname this could be anything

git branch -M main 
# rename current branch ot main, forced by -M even if main already exists elsewhere
#-m is regular rename failing if name exists elsewhere

git push -u origin main
# push local main branch to remote orgin
# if main does not exist locally github will create it
# -u means upstream tracking, From now on, link my local main to origin/main
# This means future pushes can simply be git push instead of git push origin main

git fetch # kinda like git status but gets information of remote repo, run fetch then status for remote checkup
```

What if I want to make changes on github and then have them reflect on the local?
```powershell
# First make the changes needed then commit.
# LOCAL:  A → B → C
# REMOTE: A → B → C → D  (For example edited README on GitHub)

git pull
# “Bring remote changes into my local repo”

# LOCAL:  A → B → C → D ✅
# REMOTE: A → B → C → D
```

What if there are local changes and remote changes to be added at the same time?
```powershell
# LAST STABLE STATE: A → B → C
# LOCAL:  A → B → C → (E, only staged, i.e. git add)
# REMOTE: A → B → C → (D, committed to remote)

git stash # Temporarily save some changes then delete them (think like a cut and paste Ctrl X)
# LOCAL:  A → B → C
git pull # Bring remote changes into repo
# LOCAL: A → B → C → D
git stash pop # Bring back the local change back on top of whatever existing stuff is there
# LOCAL: A → B → C → D → E
```

## �💡 Notes
- You do not need to close the venv for Git commands like `git status` or `git commit`
- Keep `.venv/` out of Git by adding it to `.gitignore`
- VS Code can usually detect `.venv` automatically when you open the workspace
