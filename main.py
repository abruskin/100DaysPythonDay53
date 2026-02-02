from selenium.webdriver.support import expected_conditions


import bs4
import requests as r
from bs4 import BeautifulSoup
import selenium
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

google_sheet = "https://docs.google.com/forms/d/e/1FAIpQLSdyldNKThjdzqLWs4pS7ZuItsyUzDmTGEeikXvWl1nhoFKryQ/viewform?usp=dialog"
zillow_clone="https://appbrewery.github.io/Zillow-Clone/"

response = r.get(zillow_clone)
soup=BeautifulSoup(response.text, "html.parser")

prices=[price.text for price in soup.find_all(attrs={"data-test":"property-card-price"})]
# print(prices)

addresses=[address.text.strip() for address in soup.find_all(attrs={"data-test": "property-card-addr"})]
# print(addresses)

links=[link.get("href") for link in soup.find_all(attrs={"data-test": "property-card-link"})]
# print(links)

# for n in range(0, len(prices)):
#     driver = webdriver.Chrome()
#     driver.get(google_sheet)
#     print(f"{prices[n]}, {addresses[n]}, {links[n]}")
#
#     price_xpath='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'
#     price_input=WebDriverWait(driver, 10).until(
#         expected_conditions.presence_of_element_located((By.XPATH, price_xpath))
#     )
#
#     address_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'
#     address_input = WebDriverWait(driver, 10).until(
#         expected_conditions.presence_of_element_located((By.XPATH, address_xpath))
#     )
#
#     link_xpath='//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'
#     link_input = WebDriverWait(driver, 10).until(
#         expected_conditions.presence_of_element_located((By.XPATH, link_xpath))
#     )
#     price_input.send_keys(prices[n])
#     address_input.send_keys(addresses[n])
#     link_input.send_keys(links[n])
#     driver.find_element(By.CLASS_NAME, "uArJ5e UQuaGc Y5sE8d VkkpIf QvWxOd").click()
#     driver.quit()


driver = webdriver.Chrome()
driver.get(google_sheet)


price_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[2]/div/div/div[2]/div/div[1]/div/div[1]/input'
price_input = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_element_located((By.XPATH, price_xpath))
)

address_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[1]/div/div/div[2]/div/div[1]/div/div[1]/input'
address_input = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_element_located((By.XPATH, address_xpath))
)

link_xpath = '//*[@id="mG61Hd"]/div[2]/div/div[2]/div[3]/div/div/div[2]/div/div[1]/div/div[1]/input'
link_input = WebDriverWait(driver, 10).until(
    expected_conditions.presence_of_element_located((By.XPATH, link_xpath))
)
price_input.send_keys(prices[0])
address_input.send_keys(addresses[0])
link_input.send_keys(links[0])
driver.find_element(By.CLASS_NAME, "uArJ5e UQuaGc Y5sE8d VkkpIf QvWxOd").click()
driver.quit()

# driver = webdriver.Chrome()
# driver.get(google_sheet)
# input_elements=[]

# field_forms=driver.find_elements(By.CLASS_NAME, "whsOnd zHQkBf")
# input_elements.append(driver.find_elements(By.XPATH, "//input[contains(@class, 'whsOnd zHQkBf')]"))
# driver.find_element(By.XPATH, "//input[contains(@class, 'whsOnd zHQkBf')]").send_keys(prices[0])

#
# try:
#     address_input = WebDriverWait(driver, 10).until(
#         expected_conditions.presence_of_element_located((By.XPATH, "//input[contains(@class, 'whsOnd zHQkBf')]"))
#     )
#     address_input.send_keys(addresses[0])
# except:
#     pass



