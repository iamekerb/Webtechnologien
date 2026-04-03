# Boran Eker – Portfolio Website (FHNW Web Technologies)

Welcome to the official repository of the personal portfolio website of **Boran Eker**, developed for the course **Web Technologies (WET)** at the **University of Applied Sciences and Arts Northwestern Switzerland (FHNW)**.

This Django-based web application presents work experience, education, and personal projects in an interactive and filterable format. It is designed for easy local deployment and serves as both a showcase of technical skills and a structured representation of career progress.

---

## 🌐 Overview

This project provides:

- ✅ A clean overview of professional experience, education, and projects  
- 🔍 Smart search and tag-based filtering  
- 🧱 Modular architecture using Django (models, views, templates)  
- ⚙️ Admin interface for content management (optional)

---

## 🧰 Requirements

Before running the project, ensure that you have the following installed:

- [Python 3.11](https://www.python.org/downloads/release/python-3117/)
- `pip` (Python’s package manager)
- Optional: a virtual environment tool (e.g., `venv`)

---

## ⚙️ Local Setup

### 1. Create a virtual environment

```bash
python -m venv venv
```

### 2. Activate the virtual environment

macOS / Linux:

```bash
source venv/bin/activate
```

Windows PowerShell:

```bash
venv\Scripts\activate
```

### 3. Install the dependencies

```bash
pip install -r requirements.txt
```

### 4. Apply database migrations

```bash
python manage.py migrate
```

### 5. Load initial data from fixtures

```bash
python manage.py loaddata initial_data.json
```

### 6. Run the development server

```bash
python manage.py runserver
```
➡ Then open your browser at: http://localhost:8000


### 📁 Project Structure

The following overview shows the main structure of the Django project, including key modules, templates, static files, and configuration scripts:

```plaintext
portfolio-eker-boran/                         
│
├── manage.py                   
├── db.sqlite3                  
├── initial_data.json           
│
├── mysite/                     
│   └── __init__.py
│   └── asgi.py
│   └── settings.py
│   └── urls.py
│   └── wsgi.py
│
├── polls/                      
│   ├── __init__.py
│   ├── admin.py                
│   ├── apps.py
│   ├── models.py               
│   ├── views.py                
│   ├── urls.py                 
│   ├── filters.py              
│
│   ├── migrations/             
│   │   ├── __init__.py
│   │   └── 0001_initial.py
│
│   ├── static/                 
│   │   └── polls/
│   │       ├── style.css
│   │       ├── Fuji.png
│   │       ├── github.png
│   │       ├── linkedin.png
│   │       ├── mail.png
│   │       ├── me.jpg
│   │       ├── education/      
│   │       ├── experience/
│   │       └── project/
│
│   ├── templates/              
│   │   ├── about.html
│   │   ├── education.html
│   │   ├── experience.html
│   │   ├── index.html
│   │   ├── projects.html
│   │   └── search.html
│
│   └── tests/                  
│       ├── __init__.py
│       ├── test_models.py
│       ├── test_search.py
│       └── test_views.py
```



