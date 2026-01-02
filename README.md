# Web-Based Application Performance Analytics Tool

## Overview

This project is a lightweight **Application Performance Analytics Tool** built to understand and analyze how a web application behaves under use.

The goal of the project is not to build a flashy product, but to simulate how **internal engineering teams** monitor application performance, track latency, and debug issues using logs and metrics.

It focuses on **observability, clarity, and engineering fundamentals** rather than frontend-heavy features.

---

## What This Project Does

- Measures backend request response time (in milliseconds)
- Logs performance data with timestamps
- Stores metrics persistently using SQLite
- Computes useful analytics such as:
  - Total number of requests
  - Average response time
  - Maximum response time observed
- Displays all metrics on a clean, internal-style dashboard
- Auto-refreshes the dashboard to show live updates
- Provides short hover explanations for each metric
- Includes centralized error handling and logging

---

## Why This Project

Many student projects focus on UI or CRUD functionality.  
This project was built to explore **how applications are monitored and analyzed after they are deployed**, which is a key part of application engineering and production support roles.

The design and feature choices were intentionally kept simple to reflect **real internal tools**, where clarity and usefulness matter more than visual complexity.

---

## Tech Stack

- **Backend:** Python, Flask  
- **Database:** SQLite  
- **Frontend:** HTML, CSS (no frontend frameworks)  
- **Logging:** Python logging module  

---

## Project Structure

```text
web-performance-analytics-tool/
- app.py
- requirements.txt
- README.md
- .gitignore
- database/
  - init_db.py
  - metrics.db
- logs/
  - app.log
- static/
  - css/style.css
  - js/script.js
- templates/
  - dashboard.html
```

## How It Works (High Level)

1. Each incoming request is timed on the backend
2. The response time is logged and stored in the database
3. Aggregated analytics are computed from stored data
4. The dashboard displays both live and historical metrics

---

## Running the Project Locally

```bash
# Clone the repository
git clone <repository-url>
cd web-performance-analytics-tool

# Create and activate virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
cd database
python init_db.py
cd ..

# Run the application
python app.py
```