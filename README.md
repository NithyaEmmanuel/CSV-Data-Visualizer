# CSV Visualizer Desktop App

An interactive **desktop dashboard** to upload CSV files and generate dynamic visualizations using **Marimo + PyWebView + Matplotlib**.

---

## Features

* Upload any CSV file
* View data in table format
* Generate:

  * Scatter charts
  * Line charts
  * Bar charts
  * Area charts
  * Histograms
* Select X & Y columns dynamically
* Control number of rows displayed
* Runs as a standalone desktop window

---

---
## Complete Setup & Installation Commands

Follow these commands step-by-step to run the project locally.

---

### Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/YOUR_REPO.git
cd YOUR_REPO
```

---

### Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

### Activate Virtual Environment

#### Windows (CMD):

```bash
venv\Scripts\activate
```

#### Windows (PowerShell):

```bash
venv\Scripts\Activate.ps1
```

---

### Install All Dependencies 

```bash
pip install marimo pandas matplotlib pywebview pyinstaller
```

#### OR install manually 

```bash
pip install marimo pandas matplotlib pywebview
```
only when required to run the app (not build exe)

---

## Run the Desktop Application

```bash
python app1.py
```

This launches the CSV Visualizer inside a desktop window.

---

## Build Standalone EXE (Optional)

```bash
pyinstaller app1.spec
```

After build completes, the executable will be located at:

```
dist/app1/app1.exe
```

Double-click the EXE to run the application without installing Python.

