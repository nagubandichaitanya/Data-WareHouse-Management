# Data Warehouse Management (Django + HTML/CSS/JS + SQL)

This project is a starter data warehouse management system with:

- Django backend and ORM
- SQL schema reference (`sql/schema.sql`)
- HTML templates for UI
- CSS styling
- JavaScript client-side table filtering

## Features

- Product and category management
- Inventory dashboard with metrics
- Low-stock tracking
- Create, update, and delete products
- Search by SKU, name, category, and warehouse location

## Tech Stack

- HTML, CSS, JavaScript
- Django
- SQLite (default SQL database)

## Run Locally

1. Open terminal in the project folder:

   `C:\Users\nchay\Documents\datawarehouse_management`

2. Run migrations:

   `python manage.py makemigrations`

   `python manage.py migrate`

3. (Optional) Create admin user:

   `python manage.py createsuperuser`

4. Start server:

   `python manage.py runserver`

5. Open:

   `http://127.0.0.1:8000/`

## Notes

- Django models are in `warehouse/models.py`.
- Routes are in `warehouse/urls.py`.
- Frontend templates are in `templates/`.
- Static CSS/JS files are in `static/warehouse/`.
