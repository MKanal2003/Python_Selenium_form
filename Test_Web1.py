import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

# Launch browser
driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.maximize_window()

# Verify title
title = driver.title
assert "ProtoCommerce" in title
print("✅ Successfully opened ProtoCommerce website")

# Fill the form
driver.find_element(By.NAME, "name").send_keys("Mallikarjuna Kanal")
time.sleep(1)

driver.find_element(By.NAME, "email").send_keys("mkanal2023@gmail.com")
time.sleep(1)

driver.find_element(By.ID, "exampleInputPassword1").send_keys("123456789")
time.sleep(1)

driver.find_element(By.ID, "exampleCheck1").click()
time.sleep(1)

gender = Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
gender.select_by_visible_text("Male")
time.sleep(1)

driver.find_element(By.ID, "inlineRadio2").click()
time.sleep(1)

driver.find_element(By.NAME, "bday").send_keys("29/09/2025")
time.sleep(1)

driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()
time.sleep(2)

# Capture success message
success_msg = driver.find_element(By.CLASS_NAME, "alert-success").text
print("🎉 Form submitted successfully:", success_msg)

# Capture entered name
entered_name = driver.find_element(By.NAME, "name").get_attribute("value")
print("Entered name:", entered_name)

driver.close()
