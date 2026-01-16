# Task Management API with CLI Interface

A simple Task Management system built using **FastAPI**, **SQLite**, and **Python CLI**.  
The application provides a RESTful API and a command-line interface to manage tasks.

---

# Features

- Create, read, update, and delete tasks
- Mark tasks as complete or pending
- Assign priority levels (low, medium, high)
- Filter tasks by status and priority
- Persistent storage using SQLite
- Command-line interface (CLI) for task operations
- Automatic API documentation via Swagger UI

---

1. git clone <repository-url>
cd task_manager

2. create virtual environment
python -m venv venv
venv\Scripts\activate

3. install requirements.txt
pip install -r requirements.txt

4. Running the API
uvicorn app.main:app --reload

5. CLI run
python -m cli.cli create --title "Learn FastAPI" --priority high

#to view lsit
python -m cli.cli list


