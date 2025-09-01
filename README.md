# Smart Shopping Assistant API

## Overview
This project is a FastAPI backend for a Smart Shopping Assistant.  
It provides API endpoints to support shopping-related tasks.

## Requirements
- Python 3.8+
- `pip` for package management
- `virtualenv` (optional but recommended)
- `uvicorn` (for running the server)

## Setup

### 1. Clone the repository
```bash
git clone <your-repo-url>
cd <repo-folder>

2. Create a virtual environment
uv venv env


3. Activate the virtual environment

Windows (PowerShell)

.\env\Scripts\Activate.ps1


If activation fails due to execution policy, run:

Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass


Windows (CMD)

env\Scripts\activate


Linux / macOS

source env/bin/activate

4. Install dependencies
uv pip install -r requirements.txt


5. Build / Sync (if needed)
# Example placeholder commands for build or sync
uv sync
uv build

6. Install Uvicorn (if not installed)
pip install uvicorn

Running the Project
1. Using the Python script
python main.py run

2. Using Uvicorn
uvicorn app.main:app --reload
