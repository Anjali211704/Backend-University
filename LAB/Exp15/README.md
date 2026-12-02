# Experiment 15 – Django To-Do Application

## Aim

To develop a To-Do application using Django and SQLite, implement CRUD operations and demonstrate static files and reusable Django templates.

## Technologies Used

- Python
- Django
- SQLite
- HTML5
- CSS3
- Django Template Language

## Theory

Django follows the Model-View-Template architecture.

- Model: Defines the database structure.
- View: Processes requests and performs application operations.
- Template: Displays information to the user.

## Features

- Add new tasks.
- Display all tasks.
- Mark tasks as completed or incomplete.
- Delete tasks.
- Persistent SQLite database storage.
- Django administration panel.
- External CSS using the static directory.
- Template inheritance using extends.
- Reusable templates using include.

## Django Commands Used

| Command | Purpose |
|---|---|
| startproject | Creates a Django project |
| startapp | Creates a Django application |
| makemigrations | Generates database migration files |
| migrate | Applies migrations to the database |
| createsuperuser | Creates an administrator account |
| check | Checks the project configuration |
| runserver | Starts the development server |
| findstatic | Locates static files |

## Lab Assignment Implementation

### Static Files

The stylesheet is stored in todo/static/todo/style.css and loaded using Django's static template tag.

### Template Inheritance

A common base.html template was created. The task list and add task pages inherit the common layout using extends.

### Reusable Templates

The header.html and _task_item.html templates are reused through the include template tag, making the application modular.

## How to Run

```bash
pip install -r requirements.txt
python manage.py makemigrations todo
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Application: http://127.0.0.1:8000/

Admin Panel: http://127.0.0.1:8000/admin/

## Screenshots

### Database Migrations

![Database Migrations](Screenshots/01_database_migrations.png)

### Home Page

![Home Page](Screenshots/02_home_page.png)

### Create Task

![Create Task](Screenshots/03_add_task.png)

### Task List

![Task List](Screenshots/04_task_list.png)

### Update Task

![Completed Task](Screenshots/05_completed_task.png)

### Delete Task

![Delete Task](Screenshots/06_delete_task.png)

### Database Persistence

![Database Persistence](Screenshots/07_data_persistence.png)

### Django Admin Panel

![Admin Panel](Screenshots/08_admin_panel.png)

### Static Files and Modular Templates

![Modular Templates](Screenshots/09_modular_templates.png)

### Template Inheritance

![Template Inheritance](Screenshots/10_template_inheritance.png)

## Result

Successfully developed a Django To-Do application with CRUD operations and persistent SQLite database storage. Static files, template inheritance and reusable templates were also implemented as part of the lab assignment.

## Experiment 15 – Part 2: Branded Responsive Task Tracker

### Objective

To extend the Django To-Do application using customized administration, reusable templates, static assets and responsive web design.

### Additional Features

- Customized Django Admin with list display, filtering, searching and inline editing.
- Application configuration using AppConfig.
- Reusable header and footer templates.
- Static CSS, JavaScript and logo image.
- Automatic input focus using JavaScript.
- Delete confirmation.
- Page-specific CSS using template blocks.
- Responsive layout for desktop and mobile screens.

### Difference Between admin.py and apps.py

| admin.py | apps.py |
|---|---|
| Registers models in Django Admin. | Configures the Django application. |
| Customizes the administrative interface. | Defines application metadata. |
| Supports search, filtering and list display. | Supports application startup configuration. |

### Difference Between extends and include

| extends | include |
|---|---|
| Inherits the layout of a parent template. | Inserts a reusable template fragment. |
| Uses blocks for page-specific content. | Reuses common components. |
| Used for base.html inheritance. | Used for header.html and footer.html. |

### Static Assets

- CSS: todo/static/todo/css/
- JavaScript: todo/static/todo/js/app.js
- Image: todo/static/todo/images/logo.png

### Part 2 Screenshots

#### Upgraded Home Page

![Upgraded Home](Screenshots/11_upgraded_home.png)

#### Add Task Page

![Add Task](Screenshots/12_upgraded_add_task.png)

#### JavaScript Delete Confirmation

![Delete Confirmation](Screenshots/13_delete_confirmation.png)

#### Customized Admin Panel

![Customized Admin](Screenshots/14_customized_admin.png)

#### JavaScript Console

![JavaScript Console](Screenshots/15_javascript_console.png)

#### Static Assets Verification

![Static Assets](Screenshots/16_static_assets_network.png)

#### Mobile Responsiveness

![Mobile Responsive](Screenshots/17_mobile_responsive.png)

### Result

Successfully extended the existing Django To-Do application into a branded and responsive Task Tracker using customized administration, reusable templates, CSS, JavaScript and static image assets.