from selenium import webdriver
from selenium.webdriver.common.by import By
import time

navegador = webdriver.Chrome()
navegador.get("https://www.timeanddate.com/weather/brazil/sao-paulo")

temp = navegador.find_element(By.CLASS_NAME, "h2").text
print("Temperatura atual em São Paulo:", temp)


time.sleep(5)
navegador.quit()



