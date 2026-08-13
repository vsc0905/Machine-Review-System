# Machine Review System

A web-based industrial machine review and maintenance tracking system built with **Python, Flask, SQLite, HTML, CSS, and Jinja2**.

## Features

- Machine health dashboard
- Total / operational / attention / critical review statistics
- Add machine inspection reviews
- Condition score from 0–100
- Department and reviewer information
- Maintenance remarks
- Delete review records
- SQLite database for local storage
- Responsive interface

## Tech Stack

- Python
- Flask
- SQLite
- HTML5
- CSS3
- Jinja2

## Project Structure

```text
machine-review-system/
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   └── add_review.html
└── static/
    └── style.css
```

## How to Run

1. Install Python 3.10+.
2. Open the project folder in VS Code.
3. Create and activate a virtual environment:

```bash
python -m venv venv
venv\Scripts\activate
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the application:

```bash
python app.py
```

6. Open the local address shown in the terminal, normally:

```text
http://127.0.0.1:5000
```

The SQLite database is created automatically when the application starts.

## Purpose

The project demonstrates how an industrial maintenance workflow can be digitized through a simple web application, reducing dependence on manual review records and providing a centralized dashboard for machine condition monitoring.
