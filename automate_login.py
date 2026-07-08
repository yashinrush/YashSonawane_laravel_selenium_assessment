import time
import random
import string
from selenium import webdriver
from selenium.webdriver.common.by import By

def generate_random_email():
    username = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8))
    domain = ''.join(random.choices(string.ascii_lowercase, k=5))
    return f"{username}@{domain}.com"

def generate_random_password():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=10))

def main():
    print("Launching browser...")
    driver = None
    
    # Try Chrome first, fall back to Edge
    try:
        from selenium.webdriver.chrome.options import Options as ChromeOptions
        chrome_options = ChromeOptions()
        driver = webdriver.Chrome(options=chrome_options)
    except Exception as chrome_err:
        print(f"Chrome failed or not installed: {chrome_err}")
        print("Attempting to run with Microsoft Edge...")
        try:
            from selenium.webdriver.edge.options import Options as EdgeOptions
            edge_options = EdgeOptions()
            driver = webdriver.Edge(options=edge_options)
        except Exception as edge_err:
            print(f"Edge failed or not installed: {edge_err}")
            raise Exception("No compatible browser (Chrome or Edge) could be launched via Selenium.")

    try:
        url = "http://127.0.0.1:8000/login"
        print(f"Navigating to {url}...")
        driver.get(url)
        
        # Wait for page elements to load
        time.sleep(3)
        
        # Find email and password fields
        print("Locating form fields...")
        email_field = driver.find_element(By.ID, "email")
        password_field = driver.find_element(By.ID, "password")
        
        # Generate random values
        email_val = generate_random_email()
        pass_val = generate_random_password()
        
        print(f"Entering email: {email_val}")
        email_field.send_keys(email_val)
        
        print(f"Entering password: {pass_val}")
        password_field.send_keys(pass_val)
        
        # Pause to make the entry visible
        time.sleep(3)
        
        # Click login button
        print("Submitting login form...")
        submit_btn = driver.find_element(By.CSS_SELECTOR, "button[type='submit']")
        submit_btn.click()
        
        # Pause to see the validation result (e.g. invalid credentials page reload)
        time.sleep(3)
        print("Automation completed successfully.")
        
    except Exception as e:
        print(f"An error occurred during automation: {e}")
    finally:
        if driver:
            print("Closing the browser...")
            driver.quit()

if __name__ == "__main__":
    main()
