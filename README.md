# Lincoln Bazaar Backend

Django backend for the Lincoln Bazaar project.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/sunuwar-roshan/lincoln_bazaar_backend.git
cd lincoln_bazaar_backend
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
```

### 3. Activate the virtual environment

**macOS / Linux:**

```bash
source venv/bin/activate
```

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install the required packages

```bash
pip install -r requirements.txt
```

### 5. Replace the database

Replace the existing `db.sqlite3` file in the project with the provided `db.sqlite3` file.

The project should have:

```text
lincoln_bazaar_backend/
├── db.sqlite3
├── manage.py
├── requirements.txt
├── authentication/
├── products/
├── services/
└── config/
```

### 6. Create migrations

```bash
python manage.py makemigrations
```

### 7. Apply migrations

```bash
python manage.py migrate
```

### 8. Run the server

```bash
python manage.py runserver
```

The backend will be available at:

```text
http://127.0.0.1:8000/
```

API:

```text
http://127.0.0.1:8000/api/
```

## Quick Setup

After cloning the project:

```bash
cd lincoln_bazaar_backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

Then replace `db.sqlite3` with the provided database file:


```bash
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Login Credentials or sign up new user
```bash
username: backendtest@student.com
password: test1234
```


> Make sure the virtual environment is activated whenever you work on the backend.


## Adding Products and Services Through Django Admin

After starting the server:

```bash
python manage.py runserver
```

open the Django Admin Panel:

```text
http://127.0.0.1:8000/admin/
```

### 1. Create an Admin User

If you do not already have an admin account, create one:

```bash
python manage.py createsuperuser
```

Enter the required username, email, and password.

Then log in at:

```text
http://127.0.0.1:8000/admin/
```

### 2. Add a Product

1. Open the Django Admin Panel.
2. Log in with your admin account.
3. Find **Products** in the admin dashboard.
4. Click **Products**.
5. Click **Add Product**.
6. Enter the product information.
7. Upload the product image if an image field is available.
8. Click **Save**.

The product will then be stored in the database and can be accessed through the product API.

### 3. Add a Service

1. Open the Django Admin Panel.
2. Find **Services** in the admin dashboard.
3. Click **Services**.
4. Click **Add Service**.
5. Enter the service information.
6. Upload the service image if an image field is available.
7. Click **Save**.

The service will then be stored in the database and can be accessed through the service API.

### 4. Updating or Deleting Products and Services

From the Django Admin Panel:

- Open **Products** to edit or delete products.
- Open **Services** to edit or delete services.
- Select an existing item to update its information.
- Use the delete option to remove an item.

> Keep the Django server running while using the Admin Panel.
