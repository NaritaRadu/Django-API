# Google Keep Clone - RESTful API (Django)

A RESTful API web application for note-taking (inspired by Google Keep), built with Python and Django. The project exposes full CRUD (Create, Read, Update, Delete) endpoints to manage notes seamlessly.

## 🚀 Key Features

- **RESTful API Architecture**: Clean and structured endpoints for resource management.
- **Full CRUD Operations**:
  - **Create**: Add new notes (title, content etc.).
  - **Read**: Fetch all notes or retrieve a specific note by ID.
  - **Update**: Modify existing notes with partial (`PATCH`) or complete (`PUT`) updates.
  - **Delete**: Remove notes permanently.


## 🛠️ Tech Stack

- **Backend**: Python, Django, Django REST Framework (DRF)
- **Database**: SQLite 


## 🛠️ Prerequisites & Installation

1. **Clone the repository:**
   ```bash
   git clone <LINK-REPO-GITHUB>
   cd Django-API
2. **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv

3. **Install dependencies:**
    ```bash
    pip install -r requirements.txt

4. **Run database migrations:**
    ```bash
    python manage.py migrate

5. **Running the App Locally**
    ```bash
    python manage.py runserver

6. Open http://localhost:8000 in your browser.