
# ShortLink — URL Shortener API

## Project Overview

ShortLink is a Python backend application built using FastAPI.
It allows users to create shortened URLs and retrieve their
original website addresses.

## Technologies Used

- Python
- FastAPI
- SQLite
- Pydantic
- pytest
- HTTPX

## Features
- Finding links
- Generate code
- Redirecting links
- Checking statuses



## Installation and Running

### Step 1 — Install Dependencies

Install the required Python packages:

```powershell
python -m pip install -r requirements.txt
```

### Step 2 — Start the Server

Run the FastAPI application:

```powershell
python -m uvicorn api:app --reload
```

### Step 3 — Access the API

Open the following address in your browser:

http://127.0.0.1:8000/docs

This opens FastAPI's interactive API documentation.
