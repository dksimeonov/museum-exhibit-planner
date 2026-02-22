# Museum Exhibit Planner

A Django web application for managing museum artifacts, exhibits and curators (staff).

## Features
- **Artifacts** (CRUD)
- **Exhibits** (CRUD)
- **Curators (Staff)** (CRUD)
- Assign curators and artifacts to exhibits
- Filter exhibits by status (Draft / Open / Closed)
- Custom template filter for shortening long text
- Custom 404 page
- Bootstrap
- Navigation across all pages

---

## Installation & Setup

Before running the project, create a local PostgreSQL database and update the 'DATABASES' configuration in 'settings.py' with your own credentials:

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "your_database_name",
        "USER": "your_postgres_user",
        "PASSWORD": "your_postgres_password",
        "HOST": "127.0.0.1",
        "PORT": "5432",
    }
}
```

1.Clone the repository
``` bash
git clone <repository-url>
```

2.Create and activate virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Mac/Linux
.venv\Scripts\activate     # Windows
```

3.Install dependencies:
``` bash
pip install -r requirements.txt
```
Note: PostgreSQL driver (psycopg) is included in the requirements.txt file.

4.Run migrations:
``` bash
python manage.py migrate
```

5.Create superuser (optional):
``` bash
python manage.py runserver
```

6.Open in browser:
``` bash
http://127.0.0.1:8000/
```

---

## How to Use

- Use the navigation menu to access Artifacts, Exhibits and Staff pages.
- Create curators first, then create artifacts.
- Create exhibits and assign curators and artifacts to them.
- Use the status filter on the Exhibit page to view Draft (Exhibit in developing process), Open or Closed exhibits.