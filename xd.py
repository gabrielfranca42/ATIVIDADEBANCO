from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com/search?q=cotacao+do+dolar")

time.sleep(3)

valor = driver.find_element(By.XPATH, "//span[contains(text(),'R$')]").text
print(valor)

print("rodando...")
driver.quit()