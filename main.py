from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")

# TC01: Valid credentials
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
assert "Products" in driver.page_source

# TC02: Invalid credentials
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("invalid_user")
driver.find_element(By.ID, "password").send_keys("wrong_pass")
driver.find_element(By.ID, "login-button").click()
assert "Username and password do not match" in driver.page_source

# TC03: Empty fields
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "login-button").click()
assert "Username is required" in driver.page_source

# TC04: Empty password
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "login-button").click()
assert "Password is required" in driver.page_source

# TC05: Locked out user
driver.get("https://www.saucedemo.com/")
driver.find_element(By.ID, "user-name").send_keys("locked_out_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()
assert "Sorry, this user has been locked out" in driver.page_source

driver.quit()
