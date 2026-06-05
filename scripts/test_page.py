from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://cattendee.abstractsonline.com/meeting/21276/presentation/6163")

time.sleep(3)

print(driver.find_element(By.TAG_NAME, "body").text)

driver.quit()