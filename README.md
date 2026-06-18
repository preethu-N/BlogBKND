# Django Blog Backend API

A secure, RESTful backend API for a Blogging application built using Django and Django REST Framework (DRF). The application provides robust authentication (supporting both username and email login), post management, comment system, and strict owner-based access controls.

## Features

1. **User Authentication:**
   - JWT-based authentication using `djangorestframework-simplejwt`.
   - Dual-authentication backend supporting both **username** and **email** login.
   - Built-in Django Admin support for administrators to manage and create users.
2. **Blog Post Management:**
   - CRUD (Create, Read, Update, Delete) endpoints for blog posts.
   - Post listing ordered by latest creation date.
   - Access control ensuring any visitor can read posts, but only authenticated users can create posts.
3. **Comment System:**
   - CRUD endpoints for comments on blog posts.
   - Auto-linked to the authenticated user on comment creation.
4. **Access Control & Safety:**
   - Custom `IsOwnerOrReadOnly` permission rule: Only the owner (author/creator) of a post or comment can modify (update/delete) it.

---

## Tech Stack

- **Framework:** Django 6.0+
- **API Tooling:** Django REST Framework (DRF)
- **Token Security:** SimpleJWT (JSON Web Token)
- **Database:** SQLite (default)

---

## Directory Structure

```
BlogBknd/
├── env/                    # Python virtual environment
├── bloggers/               # Django Project Root
│   ├── bloggers/           # Project settings & root URLs
│   ├── blogapp/            # App for auth, custom backends & views
│   ├── posts/              # App for blog posts & permissions
│   ├── comments/           # App for comments
│   ├── manage.py           # Django management CLI
│   └── db.sqlite3          # SQLite database file
└── README.md               # This README file
```

---

## Setup & Running Locally

### 1. Prerequisites
Ensure you have Python installed.

### 2. Activate the Virtual Environment
On Windows (PowerShell):
```powershell
.\env\Scripts\Activate.ps1
```

### 3. Run Migrations
Navigate to the Django project directory and run migrations to set up your database schema:
```bash
cd bloggers
python manage.py migrate
```

### 4. Create a Superuser (Administrator)
To access the Django Admin panel and create users:
```bash
python manage.py createsuperuser
```
Follow the prompts to enter a username, email, and password.

### 5. Run the Server
Start the local development server:
```bash
python manage.py runserver
```
The server will start at `http://127.0.0.1:8000/`.

---

## Running Tests

To run the automated API test suite:
```bash
python manage.py test
```

---

## API Endpoints

### 1. Authentication
* **Get JWT Token:** `POST /api/token/`
  * Body: `{"username": "<username_or_email>", "password": "<password>"}`
* **Refresh JWT Token:** `POST /api/token/refresh/`
  * Body: `{"refresh": "<refresh_token>"}`
* **Sign In (Custom View):** `POST /api/auth/signin/`
  * Body: `{"email": "<username_or_email>", "password": "<password>"}`
  * Response: Returns user info along with access and refresh tokens.

### 2. Blog Posts
* **List Posts:** `GET /api/posts/` (Public)
* **Post Details:** `GET /api/posts/<id>/` (Public)
* **Create Post:** `POST /api/posts/` (Authenticated users only)
  * Body: `{"title": "Title", "content": "Content", "category": "General", "image": "URL"}`
* **Update Post:** `PUT/PATCH /api/posts/<id>/` (Owner only)
* **Delete Post:** `DELETE /api/posts/<id>/` (Owner only)

### 3. Comments
* **List Comments:** `GET /api/comments/` (Authenticated users only)
* **Create Comment:** `POST /api/comments/` (Authenticated users only)
  * Body: `{"post": <post_id>, "text": "Comment content here"}`
* **Update Comment:** `PUT/PATCH /api/comments/<id>/` (Owner only)
* **Delete Comment:** `DELETE /api/comments/<id>/` (Owner only)
