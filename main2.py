from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.common.by import By
import time


# Configurações
options = webdriver.ChromeOptions()
options.headless = False


navegador = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)



navegador.get("https://books.toscrape.com")


time.sleep(20)


alo = navegador.find_elements(By.CSS_SELECTOR, ".product_pod")[:5]


for livro in  alo:
 

  titulo = livro.find_element(By.CSS_SELECTOR, "h3 a").get_attribute("title")
  preco = livro.find_element(By.CSS_SELECTOR, ".price_color").text
  print(f"Título: {titulo} | Preço: {preco}")

time.sleep(5)
navegador.quit()

