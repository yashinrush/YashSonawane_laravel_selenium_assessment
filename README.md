# Laravel & Web Automation Assessment

This repository contains the completed tasks for the Laravel, Database, and Python Selenium automation assessment. 

---

## Task Outputs & Project Layout

The repository is structured as follows:

* **[automate_login.py](automate_login.py)**: Python Selenium script that automates loading the login page, generating random email/password inputs, and submitting.
* **[submission.md](submission.md)**: Submission document outlining the technical approach and troubleshooting steps taken.
* **[main-laravel/](main-laravel/)**: The Laravel project folder.
  * **Database SQL Dump**: The corrected database file is located at `main-laravel/main-laravel/db/db.sql` (configured with `utf8mb4_unicode_ci` for database engine compatibility).
  * **Login View**: `main-laravel/main-laravel/resources/views/caller/auth/login.blade.php`
  * **Integrated Calendar View**: `main-laravel/main-laravel/resources/views/app-calendar.blade.php`
  * **Routes**: `/login` and `/html-page` (defined in `main-laravel/main-laravel/routes/web.php`).
  * **Autoloader Helpers**: Custom helpers defined in `main-laravel/main-laravel/app/helpers.php` and `helpers2.php`.

---

## Setup & Running Locally

### 1. Database Setup
1. Create a MySQL database named `myad`.
2. Import the SQL dump located at `main-laravel/main-laravel/db/db.sql`:
   ```bash
   mysql -u root -p myad < main-laravel/main-laravel/db/db.sql
   ```

### 2. Laravel Environment Configuration
1. Open `main-laravel/main-laravel/.env`.
2. Configure your local database credentials and server port:
   ```ini
   DB_CONNECTION=mysql
   DB_HOST=127.0.0.1
   DB_PORT=3307          # Update to your local MySQL port (e.g. 3306 or 3307)
   DB_DATABASE=myad
   DB_USERNAME=root
   DB_PASSWORD=
   APP_URL=http://127.0.0.1:8000/
   ```

### 3. Run the Development Server
1. Navigate to the Laravel project directory:
   ```bash
   cd main-laravel/main-laravel
   ```
2. Start the artisan server:
   ```bash
   php artisan serve --host=127.0.0.1 --port=8000
   ```
3. Open your browser and navigate to:
   * **Login Page**: `http://127.0.0.1:8000/login`
   * **Calendar Page**: `http://127.0.0.1:8000/html-page`

---

## Running the Selenium Automation Script

The script requires Python 3 and the `selenium` library.

### 1. Install Dependencies
```bash
pip install selenium
```

### 2. Run the Script
From the root directory, execute:
```bash
python automate_login.py
```

* **Note**: The script will automatically try to run with **Google Chrome**. If Chrome is not installed, it has a built-in fallback to use **Microsoft Edge**.
