from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time
from typing import Dict, List

class SeleniumFormBot:
    def __init__(self, driver_path: str = None, headless: bool = False):
        """
        Initialize Selenium-based form bot
        
        Args:
            driver_path: Path to ChromeDriver
            headless: Run in headless mode
        """
        options = webdriver.ChromeOptions()
        
        if headless:
            options.add_argument('--headless')
        
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = webdriver.Chrome(options=options)
        self.wait = WebDriverWait(self.driver, 10)
    
    def navigate_to_form(self, url: str):
        """Navigate to form page"""
        self.driver.get(url)
        time.sleep(2)  # Wait for page to load
    
    def fill_form_fields(self, field_data: Dict[str, str]):
        """
        Fill form fields using CSS selectors or XPaths
        
        Args:
            field_data: Dictionary mapping field selectors to values
        """
        for selector, value in field_data.items():
            try:
                # Try different ways to find element
                try:
                    element = self.wait.until(
                        EC.presence_of_element_located((By.CSS_SELECTOR, selector))
                    )
                except:
                    element = self.wait.until(
                        EC.presence_of_element_located((By.XPATH, selector))
                    )
                
                element.clear()
                element.send_keys(value)
                time.sleep(0.5)  # Small delay between inputs
                
            except Exception as e:
                print(f"Could not find element {selector}: {e}")
    
    def submit_form(self, submit_selector: str):
        """Submit the form"""
        try:
            submit_button = self.wait.until(
                EC.element_to_be_clickable((By.CSS_SELECTOR, submit_selector))
            )
            submit_button.click()
            print("Form submitted successfully")
        except Exception as e:
            print(f"Error submitting form: {e}")
    
    def close(self):
        """Close the browser"""
        self.driver.quit()

# Example usage for Selenium bot
def selenium_example():
    bot = SeleniumFormBot(headless=False)
    
    try:
        # Navigate to form
        bot.navigate_to_form("https://example.com/contact")
        
        # Define form fields (using CSS selectors)
        form_data = {
            'input[name="name"]': 'John Doe',
            'input[name="email"]': 'john@example.com',
            'textarea[name="message"]': 'Test message from Selenium bot'
        }
        
        # Fill form
        bot.fill_form_fields(form_data)
        
        # Submit
        bot.submit_form('button[type="submit"]')
        
        # Wait for submission to complete
        time.sleep(3)
        
    finally:
        bot.close()

## Configuration file for form data
"""
config.json example:
{
  "forms": [
    {
      "url": "https://example.com/form",
      "method": "post",
      "fields": {
        "name": {
          "selector": "input#name",
          "value": "John Doe",
          "required": true
        },
        "email": {
          "selector": "input#email",
          "value": "john@example.com",
          "required": true
        }
      },
      "submit_selector": "button[type='submit']"
    }
  ]
}
"""

if __name__ == "__main__":
    # Run basic bot example
    bot = FormSubmissionBot("https://httpbin.org")
    
    # Test with a public test endpoint
    test_data = {
        'custname': 'Test User',
        'custtel': '1234567890',
        'custemail': 'test@example.com',
        'size': 'medium',
        'topping': ['bacon', 'cheese'],
        'delivery': '12:00',
        'comments': 'Test order'
    }
    
    try:
        response = bot.submit_form(
            "https://httpbin.org/post",
            test_data
        )
        print(f"Response status: {response.status_code}")
        print(f"Response JSON: {response.json()}")
    except Exception as e:
        print(f"Test failed: {e}")
    
    # Uncomment to run Selenium example
    # selenium_example()