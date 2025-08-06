from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time


# Configurações
options = webdriver.ChromeOptions()
options.headless = False


navegador = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)



navegador = webdriver.Chrome()
navegador.get("https://quotes.toscrape.com")


time.sleep(20)




titulo = navegador.find_elements(By.CLASS_NAME, "text")

titulos = navegador.find_elements(By.CLASS_NAME, "quote")

print(f"\n Resultados para: {titulo}\n")
for i in range(5):
    print(f"{i+1}. {titulos[i].text}")


time.sleep(8)

