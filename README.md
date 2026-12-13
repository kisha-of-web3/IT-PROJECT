# Department Records Management System

A simple web application for managing departmental records. Users can **add, view, search, edit and delete** departments.

## Technology used

| Part | Technology |
|---|---|
| Frontend | HTML, CSS and vanilla JavaScript, served with Django Templates |
| Backend | Python with Django 5.2 |
| Database | MySQL 8.4 |
| Database driver | mysqlclient, which lets Python talk to MySQL |

## What each department stores

| Field | Notes |
|---|---|
| ID | Created automatically by Django (1, 2, 3, ...) |
| Department name | Required. Must be unique, ignoring capital letters |
| Description | Optional |
| Contact email | Required. Must be a valid email address |
| Contact phone | Required. 7 to 15 digits, may start with `+` |
| Date created | Set automatically when the record is first saved |
| Date updated | Updated automatically every time the record is saved |

## How to run it

Open the project folder in VS Code, open the terminal (Terminal > New Terminal) and run:

```
venv\Scripts\activate
python manage.py runserver
```

Then open **http://127.0.0.1:8000** in a browser. Press **Ctrl+C** in the terminal to stop the server.

MySQL must be running. It starts automatically with Windows.

### First-time setup on a new computer

1. Install Python and MySQL Server 8.4.
2. In MySQL, create the database and user:
   ```sql
   CREATE DATABASE department_records CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
   CREATE USER 'dept_user'@'localhost' IDENTIFIED BY 'your-password';
   GRANT ALL PRIVILEGES ON department_records.* TO 'dept_user'@'localhost';
   FLUSH PRIVILEGES;
   ```
3. In `records_system/`, copy `local_settings.example.py`, name the copy `local_settings.py`, and fill in the MySQL password and a secret key. This file holds the secrets and is never uploaded to GitHub.
4. In the project folder, run:
   ```
   py -3.14 -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   python manage.py migrate
   python manage.py runserver
   ```

### Optional commands

| Command | What it does |
|---|---|
| `python manage.py seed_departments` | Adds 5 sample departments. Safe to run more than once. |
| `python manage.py createsuperuser` | Creates a login for the admin panel at `/admin` |

## Live website (Railway)

The same code also runs online on [Railway](https://railway.com), with its own MySQL database:

- **`Dockerfile`** tells Railway how to build the app: install Python and the MySQL driver, install `requirements.txt`, then on each start run `migrate`, `collectstatic` and the **gunicorn** web server.
- **`settings.py`** checks whether it's running on Railway (`ON_RAILWAY`). If it is, it reads the database details from the `MYSQL_URL` variable, turns debug off, and uses **WhiteNoise** to serve the CSS and JavaScript.
- On the laptop, nothing changes: it still uses `local_settings.py` and the local MySQL server.

Railway setup (one time): create a project from this GitHub repo, add a **MySQL** database, add the variable `MYSQL_URL = ${{MySQL.MYSQL_URL}}` to the web service, then click **Generate Domain** under Networking. Every push to GitHub redeploys automatically.

## Project structure

```
IT PROJECT/
├── manage.py                  Django's command tool
├── requirements.txt           Python packages the project needs
├── Dockerfile                 How Railway builds and starts the live website
├── records_system/            Project settings
│   ├── settings.py            Database connection, installed apps, time zone
│   ├── local_settings.py      Secret key + MySQL password (stays on this computer, not on GitHub)
│   └── urls.py                Main URL map (sends requests to the departments app)
└── departments/               The app that does all the work
    ├── models.py              The Department table definition
    ├── forms.py               The add/edit form and its validation rules
    ├── views.py               The logic for each page (list, add, edit, delete)
    ├── urls.py                Which web address opens which view
    ├── admin.py               Registers Department in the admin panel
    ├── migrations/            Scripts Django generated to create the MySQL table
    ├── management/commands/   seed_departments (sample data)
    ├── templates/departments/
    │   ├── base.html                       Shared layout (header, messages, footer)
    │   ├── department_list.html            View all + search
    │   ├── department_form.html            Add AND edit (one form for both)
    │   └── department_confirm_delete.html  "Are you sure?" page
    └── static/departments/
        ├── css/style.css      Mobile-first styling
        └── js/script.js       Small improvements (see below)
```

## How each feature works

| Feature | Web address | View in `views.py` | What happens in MySQL |
|---|---|---|---|
| View all | `/` | `department_list` | `SELECT` all rows |
| Search by name | `/?q=science` | `department_list` | `SELECT ... WHERE name LIKE '%science%'` |
| Add | `/add/` | `department_add` | `INSERT` a new row |
| Edit | `/3/edit/` | `department_edit` | `UPDATE` row with ID 3 |
| Delete | `/3/delete/` | `department_delete` | `DELETE` row with ID 3 |

**One request, start to finish:**

1. The browser asks for a web address, for example `/add/`.
2. `urls.py` matches that address to a function in `views.py`.
3. The view uses the **model** to read or change data. Django's ORM turns the Python code into SQL, and **mysqlclient** sends it to MySQL.
4. The view hands the data to a **template**, which builds the HTML page.
5. The page goes back to the browser.

Adding, editing and deleting only happen when a form is **submitted** (a POST request). Simply visiting a link never changes data. Every form carries a **CSRF token**, Django's protection against fake form submissions from other websites.

## Validation

All checks run on the server in `forms.py`, so they can't be bypassed by changing the browser:

- Department name is required and can't duplicate an existing one ("science" counts the same as "Science").
- Email must be a valid email address.
- Phone must be 7 to 15 digits with an optional `+`. Spaces and dashes are removed before saving.
- Errors are shown in red under the field they belong to.

## JavaScript (`script.js`)

The app works without JavaScript. The script only improves the experience:

1. Success messages can be closed, and they disappear by themselves after 5 seconds.
2. The phone box blocks letters while you type.
3. Save buttons are disabled after one click, so a record can't be saved twice by accident.
4. Search results highlight the matching part of each department name.

## Mobile-first design

The CSS is written for phone screens first: cards stack in one column and buttons are full width. `@media` rules then add a two-column layout for tablets and laptops.

## Suggested demonstration order

1. Show the list page and point out the number of departments registered.
2. **Add** a department. Then try a duplicate name, a bad email and letters in the phone number to show the validation errors.
3. **Search** for part of a name and show the highlighted match. Then search for something that doesn't exist.
4. **Edit** the department and show that "Last updated" changes while "Created" stays the same.
5. **Delete** it and show the confirmation page.
6. Optional: open MySQL Workbench or the MySQL command line and run `SELECT * FROM departments_department;` to show the data really is in MySQL.
7. Optional: press Ctrl+Shift+M in Chrome's developer tools to show the phone layout.
