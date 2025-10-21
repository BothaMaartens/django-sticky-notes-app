# Sticky Notes Application Setup Guide

This guide details the steps required to set up and run the Django-based Sticky Notes application locally.

## Prerequisites

* Python (3.8 or higher)

* `pip` (Python package installer)

## 1. Project Setup

### 1.1 Create a Virtual Environment

It is highly recommended to use a virtual environment to manage project dependencies. This command creates a new environment named `Sticky_Notes_env`:

python -m venv Sticky_Notes_env


### 1.2 Activate the Environment

You must activate the virtual environment before installing dependencies or running the server.

* **Windows (Command Prompt):**

Sticky_Notes_env\Scripts\activate.bat


* **Windows (PowerShell):**

Sticky_Notes_env\Scripts\Activate.ps1


* **macOS / Linux:**

source Sticky_Notes_env/bin/activate


### 1.3 Install Dependencies

With the virtual environment active, install the necessary Python packages, primarily Django (version 5.2.7 was used in development):

pip install django==5.2.7


## 2. Database and Static Files

### 2.1 Run Database Migrations

The application uses an SQLite database (`db.sqlite3` by default). You must apply the initial database migrations to create the necessary tables, including the `Note` model.

python manage.py makemigrations notes python manage.py migrate


*(Note: Replace `notes` with your actual app name, e.g., `Sticky_Notes_App`, if it differs)*

### 2.2 Collect Static Files (Optional but Recommended)

If the application were deployed, you would need to collect static files (CSS, JS). For local development, this step is usually not mandatory, but it's good practice:

python manage.py collectstatic


## 3. Run the Application

Start the Django development server.

python manage.py runserver


The application should now be accessible in your web browser at:

[**http://127.0.0.1:8000/**](https://www.google.com/search?q=http://127.0.0.1:8000/)

## 4. Testing

To ensure the application's core logic (CRUD functionality and model integrity) is working as expected, run the included unit tests.

### 4.1 Run the Test Suite

Execute the following command in the terminal to run all tests within the `notes` application:

python manage.py test notes


**Expected Output:** The tests should pass, confirming that the application's URLs, views, and models are correctly configured.
