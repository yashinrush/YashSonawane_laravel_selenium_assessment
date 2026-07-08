# Assignment Completion Walkthrough

This document details the successful completion of the three required tasks for setting up the Laravel project, implementing Selenium browser automation, and integrating the calendar HTML template page.

---

## Task 1: Laravel Project Setup & Database Import

### 1. Database Configuration
* Since the system's default MySQL service (listening on port `3306`) was password-protected, we configured XAMPP's MySQL server to listen on port `3307` and ran it standalone.
* We created the database named `myad` and resolved an incompatible database collation issue. The original SQL dump had the `utf8mb4_0900_ai_ci` collation (MySQL 8.0+ specific). We updated it to `utf8mb4_unicode_ci` to match XAMPP's MariaDB/MySQL engine compatibility.
* We imported `db/db.sql` successfully:
  ```powershell
  & "C:\xampp\mysql\bin\mysql.exe" -u root -h 127.0.0.1 -P 3307 myad < db\db.sql
  ```

### 2. Laravel Setup & Code Fixes
* **Missing Autoload Files**: Created empty PHP files for `app/helpers.php` and `app/helpers2.php` to prevent the Composer autoloader from throwing errors.
* **Environment Configuration**: Set database connection settings in `.env` to target the active server port `3307`:
  ```ini
  DB_CONNECTION=mysql
  DB_HOST=127.0.0.1
  DB_PORT=3307
  DB_DATABASE=myad
  DB_USERNAME=root
  DB_PASSWORD=
  APP_URL=http://127.0.0.1:8000/
  ```
* **Dynamic Route Group Host**: Modified [web.php](file:///c:/Users/ASUS/Desktop/assignmen/main-laravel/main-laravel/routes/web.php) to use a dynamic domain based on the `APP_URL` environment setting instead of the hardcoded domain `da.adlynk.in`. This allowed local testing on `127.0.0.1`.
* **Started Laravel Server**: Started the Laravel server using `artisan serve` on port `8000`.

### 3. Login Page Verification
* The login page loads correctly at `http://127.0.0.1:8000/login`.

#### Login Page Screenshot
![Laravel Login Page](file:///C:/Users/ASUS/.gemini/antigravity-ide/brain/ea6d6750-3571-4c41-831c-3dcffa94dcf4/login_page_1783529023419.png)

---

## Task 2: Python Selenium Automation

We created a Selenium script to automate opening the login page, filling in random credentials, and submitting.

* **Script Location**: [automate_login.py](file:///c:/Users/ASUS/Desktop/assignmen/automate_login.py)
* **Design Features**:
  * Automatically generates a random email and alphanumeric password.
  * Launches **Google Chrome** with a fallback to **Microsoft Edge** to guarantee cross-browser compatibility.
  * Locates the input fields using `By.ID` (`email` and `password`).
  * Inputs the random credentials and pauses for 3 seconds so the values are visible.
  * Clicks the login submit button.
  * Quits the driver session after completion.

### Execution Log Output:
```text
Launching browser...
Navigating to http://127.0.0.1:8000/login...
Locating form fields...
Entering email: li9vty6d@jaqpz.com
Entering password: 3zdlUMwVuo
Submitting login form...
Automation completed successfully.
Closing the browser...
```

---

## Task 3: Integrating the HTML Calendar Page

We extracted the HTML template and integrated the calendar page as a Laravel route.

* **Template View Created**: Processed `html/vertical-menu-template/app-calendar.html` and saved it as [app-calendar.blade.php](file:///c:/Users/ASUS/Desktop/assignmen/main-laravel/main-laravel/resources/views/app-calendar.blade.php).
* **Relative Path Refactoring**: Replaced all relative asset paths (`../../assets/`) inside the HTML code with `{{config('app.url')}}assets/` to correctly load CSS, JS, font, and image files from the Laravel `public/assets` directory.
* **Route Definition**: Registered the `/html-page` route inside the domain route group in [web.php](file:///c:/Users/ASUS/Desktop/assignmen/main-laravel/main-laravel/routes/web.php):
  ```php
  Route::get('html-page', function () {
      return view('app-calendar');
  });
  ```
* **Verification**: Navigated to `http://127.0.0.1:8000/html-page` in the browser, showing that all scripts (FullCalendar) and styling assets load cleanly.

#### Calendar Page Screenshot (Initial View)
![Calendar Page Loaded](file:///C:/Users/ASUS/.gemini/antigravity-ide/brain/ea6d6750-3571-4c41-831c-3dcffa94dcf4/calendar_loaded_1783529360170.png)

#### Calendar Page Screenshot (Grid View)
![Calendar Page Grid View](file:///C:/Users/ASUS/.gemini/antigravity-ide/brain/ea6d6750-3571-4c41-831c-3dcffa94dcf4/calendar_grid_visible_1783529370052.png)
