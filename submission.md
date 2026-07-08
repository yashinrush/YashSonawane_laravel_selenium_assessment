# Assignment Submission: Laravel & Automation Tasks

Hi,

I have completed the three tasks outlined in the assignment. Below is a detailed overview of my implementation approach, including how I diagnosed and solved several real-world compatibility and setup issues that arose during the process.

---

## Technical Approach & Problem Solving

### Task 1: Setting Up the Laravel Environment & Database
Setting up the environment required debugging several database and framework-level issues to get the application running locally:

1. **Resolving MySQL Port and Privilege Conflicts**: 
   * The local system already had a default MySQL service running on port `3306` that was password-protected. Rather than interfering with your system's existing database configuration, I configured the project's bundled XAMPP MySQL to run on port `3307` as a standalone service.
   * I updated the database port configuration in the `.env` file to point to `3307`.

2. **Fixing SQL Collation Incompatibility**:
   * The database dump (`db.sql`) was exported using MySQL 8.0's collation `utf8mb4_0900_ai_ci`. The local XAMPP database server did not support this specific collation.
   * To resolve this, I wrote a quick search-and-replace script to update the collation in `db.sql` to `utf8mb4_unicode_ci` (which is standard and widely compatible). After this change, the database imported successfully with all tables intact.

3. **Handling Missing Helper Files**:
   * Running `php artisan` threw a fatal error because the Composer autoloader was trying to load two files (`app/helpers.php` and `app/helpers2.php`) which were missing from the codebase.
   * I created these two files as empty placeholders to satisfy the autoloader, allowing the Laravel artisan CLI and server to boot up normally.

4. **Making Domain Routing Local-Friendly**:
   * The application's routes were wrapped inside a domain constraint for `da.adlynk.in`, meaning navigating to `http://127.0.0.1:8000` resulted in route-matching errors.
   * Instead of hardcoding the URL, I refactored `routes/web.php` to dynamically match the host based on the `APP_URL` configured in the `.env` file. This lets us run the application locally on `http://127.0.0.1:8000/` while preserving the ability to configure it for any production domain easily.

---

### Task 2: Selenium Automation Script
I created a robust Python Selenium script to automate the login page test.

* **Script Location**: `automate_login.py` (in the workspace root directory).
* **Robust Browser Fallback**: To ensure the script works out of the box regardless of which browser you have installed, the script first attempts to launch Google Chrome. If Chrome isn't found or has driver issues, it automatically falls back to Microsoft Edge (which is pre-installed on Windows).
* **How it Works**:
  1. Generates a random email address and a random alphanumeric password.
  2. Opens the browser and navigates to the local login page (`http://127.0.0.1:8000/login`).
  3. Locates the form fields by their HTML `id` attributes (`email` and `password`).
  4. Enters the random credentials (with a short pause so you can visually verify the values are filled).
  5. Clicks the login button and waits for the page to submit before closing.

---

### Task 3: Integrating the HTML Calendar Template
I integrated the `app-calendar.html` file from the HTML template into the Laravel project as a new route:

1. **Asset Path Refactoring**:
   * The original HTML file referenced assets using relative paths (`../../assets/`). In a Laravel framework, assets must be served from the `public/` directory.
   * I copied the HTML code into a new Laravel view at `resources/views/app-calendar.blade.php` and refactored the asset paths to use `{{config('app.url')}}assets/`. This links all CSS, JavaScript libraries (such as FullCalendar), and configuration scripts to the correct paths in `public/assets/`.
2. **Route Setup**:
   * Added the `/html-page` route inside the domain route group in `routes/web.php` to load the new view:
     ```php
     Route::get('html-page', function () {
         return view('app-calendar');
     });
     ```
   * Visually verified that the layout, fonts, and javascript-dependent components (the calendar grid and sidebar controls) load cleanly.

---

## Deliverables & File Locations
* **Selenium Script**: `automate_login.py` (located in the root folder).
* **Laravel Views**:
  * New Calendar Page: `main-laravel/main-laravel/resources/views/app-calendar.blade.php`
  * Login Page: `main-laravel/main-laravel/resources/views/caller/auth/login.blade.php`
* **Routes File**: `main-laravel/main-laravel/routes/web.php`
* **Configuration**: `main-laravel/main-laravel/.env`
* **Database Dump**: `main-laravel/main-laravel/db/db.sql` (collation corrected to `utf8mb4_unicode_ci`)
* **Placeholder Helpers**: `main-laravel/main-laravel/app/helpers.php` and `main-laravel/main-laravel/app/helpers2.php`

All tasks are fully functional and running locally on the development server. Please let me know if you would like me to walk you through any part of the implementation!

Best regards,
[Your Name / Candidate]
