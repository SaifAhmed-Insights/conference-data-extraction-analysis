from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Chrome()

driver.get("https://meetings.asco.org/meetings/2026-asco-genitourinary-cancers-symposium/334/16923")

time.sleep(5)

# Use keyboard to reach cookie buttons
body = driver.find_element(By.TAG_NAME, "body")

for i in range(10):
    body.send_keys(Keys.TAB)
    time.sleep(0.3)

body.send_keys(Keys.ENTER)

time.sleep(5)

print(driver.find_element(By.TAG_NAME, "body").text)

time.sleep(5)
driver.quit()