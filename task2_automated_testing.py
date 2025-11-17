from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
import time
from datetime import datetime

class LoginTestAutomation:
    def __init__(self, base_url="https://practicetestautomation.com/practice-test-login/"):
        """Initialize the test automation framework"""
        self.base_url = base_url
        self.driver = None
        self.results = {
            'total_tests': 0,
            'passed': 0,
            'failed': 0,
            'test_details': []
        }
    
    def setup(self):
        """Set up the WebDriver with automatic ChromeDriver management"""
        options = webdriver.ChromeOptions()
        options.add_argument('--headless')  # Run in headless mode
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        
        # Automatically download and manage ChromeDriver
        service = Service(ChromeDriverManager().install())
        self.driver = webdriver.Chrome(service=service, options=options)
        self.driver.implicitly_wait(10)
    
    def teardown(self):
        """Clean up and close browser"""
        if self.driver:
            self.driver.quit()
    
    def log_test_result(self, test_name, status, message=""):
        """Log test results"""
        self.results['total_tests'] += 1
        if status == "PASS":
            self.results['passed'] += 1
        else:
            self.results['failed'] += 1
        
        self.results['test_details'].append({
            'test_name': test_name,
            'status': status,
            'message': message,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        })
    
    def test_valid_login(self):
        """Test Case 1: Valid credentials login"""
        test_name = "Valid Login Test"
        try:
            self.driver.get(self.base_url)
            
            # Find and fill username
            username_field = self.driver.find_element(By.ID, "username")
            username_field.send_keys("student")
            
            # Find and fill password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys("Password123")
            
            # Click submit button
            submit_button = self.driver.find_element(By.ID, "submit")
            submit_button.click()
            
            # Wait for success page
            WebDriverWait(self.driver, 10).until(
                EC.url_contains("practicetestautomation.com/logged-in-successfully/")
            )
            
            # Verify success message
            success_msg = self.driver.find_element(By.TAG_NAME, "h1")
            assert "Logged In Successfully" in success_msg.text
            
            self.log_test_result(test_name, "PASS", "Successfully logged in with valid credentials")
            return True
            
        except Exception as e:
            self.log_test_result(test_name, "FAIL", f"Error: {str(e)}")
            return False
    
    def test_invalid_username(self):
        """Test Case 2: Invalid username"""
        test_name = "Invalid Username Test"
        try:
            self.driver.get(self.base_url)
            
            # Enter invalid username
            username_field = self.driver.find_element(By.ID, "username")
            username_field.send_keys("invaliduser")
            
            # Enter valid password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys("Password123")
            
            # Click submit
            submit_button = self.driver.find_element(By.ID, "submit")
            submit_button.click()
            
            # Wait for error message
            error_msg = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.ID, "error"))
            )
            
            assert "Your username is invalid!" in error_msg.text
            
            self.log_test_result(test_name, "PASS", "Error message displayed correctly for invalid username")
            return True
            
        except Exception as e:
            self.log_test_result(test_name, "FAIL", f"Error: {str(e)}")
            return False
    
    def test_invalid_password(self):
        """Test Case 3: Invalid password"""
        test_name = "Invalid Password Test"
        try:
            self.driver.get(self.base_url)
            
            # Enter valid username
            username_field = self.driver.find_element(By.ID, "username")
            username_field.send_keys("student")
            
            # Enter invalid password
            password_field = self.driver.find_element(By.ID, "password")
            password_field.send_keys("wrongpassword")
            
            # Click submit
            submit_button = self.driver.find_element(By.ID, "submit")
            submit_button.click()
            
            # Wait for error message
            error_msg = WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located((By.ID, "error"))
            )
            
            assert "Your password is invalid!" in error_msg.text
            
            self.log_test_result(test_name, "PASS", "Error message displayed correctly for invalid password")
            return True
            
        except Exception as e:
            self.log_test_result(test_name, "FAIL", f"Error: {str(e)}")
            return False
    
    def test_empty_credentials(self):
        """Test Case 4: Empty credentials"""
        test_name = "Empty Credentials Test"
        try:
            self.driver.get(self.base_url)
            
            # Click submit without entering credentials
            submit_button = self.driver.find_element(By.ID, "submit")
            submit_button.click()
            
            # Check for HTML5 validation or error message
            username_field = self.driver.find_element(By.ID, "username")
            validation_msg = username_field.get_attribute("validationMessage")
            
            assert validation_msg or self.driver.find_element(By.ID, "error")
            
            self.log_test_result(test_name, "PASS", "Validation triggered for empty credentials")
            return True
            
        except Exception as e:
            self.log_test_result(test_name, "FAIL", f"Error: {str(e)}")
            return False
    
    def run_all_tests(self):
        """Execute all test cases"""
        print("=" * 60)
        print("AUTOMATED LOGIN TEST SUITE")
        print("=" * 60)
        
        self.setup()
        
        # Run all tests
        self.test_valid_login()
        time.sleep(1)
        self.test_invalid_username()
        time.sleep(1)
        self.test_invalid_password()
        time.sleep(1)
        self.test_empty_credentials()
        
        self.teardown()
        
        # Print results
        self.print_results()
    
    def print_results(self):
        """Print test execution results"""
        print("\n" + "=" * 60)
        print("TEST EXECUTION RESULTS")
        print("=" * 60)
        print(f"Total Tests: {self.results['total_tests']}")
        print(f"Passed: {self.results['passed']}")
        print(f"Failed: {self.results['failed']}")
        print(f"Success Rate: {(self.results['passed']/self.results['total_tests']*100):.2f}%")
        print("\nDetailed Results:")
        print("-" * 60)
        
        for test in self.results['test_details']:
            status_symbol = "✓" if test['status'] == "PASS" else "✗"
            print(f"{status_symbol} {test['test_name']}: {test['status']}")
            print(f"  Message: {test['message']}")
            print(f"  Time: {test['timestamp']}")
            print("-" * 60)

# Run the tests
if __name__ == "__main__":
    test_suite = LoginTestAutomation()
    test_suite.run_all_tests()