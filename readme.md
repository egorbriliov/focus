# 🎯 FOCUS

A Django-based web application designed for task management and personal productivity.

![Python](https://img.shields.io/badge/python-black?style=for-the-badge&logo=python&logoColor=ffdd54)
![Django](https://img.shields.io/badge/django-black.svg?style=for-the-badge&logo=django&logoColor=3CB371)
![DRF](https://img.shields.io/badge/DRF-black?style=for-the-badge&logo=django&logoColor=red)
![Redoc](https://img.shields.io/badge/Redoc-black?style=for-the-badge&logo=googledocs&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-black.svg?style=for-the-badge&logo=pytest&logoColor=white)
![Flake8](https://img.shields.io/badge/Flake8-black.svg?style=for-the-badge&logo=python&logoColor=blue)
![Markdown](https://img.shields.io/badge/markdown-%23000000.svg?style=for-the-badge&logo=markdown&logoColor=white)

---

## 🚀 Local Setup Guide

Follow these steps sequentially in your terminal to get the project running locally.

### 1. Clone the Repository

```bash
git clone https://github.com
cd focus
```

### 2. Configure the Virtual Environment

Create and activate an isolated virtual environment:

* **For macOS / Linux:**

  ```bash
  python3 -m venv .venv
  source .venv/bin/activate
  ```

* **For Windows:**

  ```bash
  python -m venv .venv
  .venv\Scripts\activate
  ```

Once activated, you should see `(.venv)` at the beginning of your terminal prompt line.

### 3. Install Dependencies

Install Django and all required packages with a single command:

```bash
pip install -r requirements.txt
```

### 4. Configure the Environment Variables

Create a file named **`.env`** in the root directory of your project and add your Django secret key (without quotes around it):

```text
DJANGO_SECRET_KEY=django-insecure-your_actual_secret_key_here
```

> ⚠️ **Important:** Never upload your `.env` file to GitHub! Make sure `.env` is explicitly listed inside your `.gitignore` file to protect your credentials.

### 5. Run Database Migrations

Set up the internal database tables:

```bash
python manage.py migrate
```

### 6. Start the Development Server

Launch the local development server:

```bash
python manage.py runserver
```

Open your browser and navigate to: [http://127.0.0](http://127.0.0)
