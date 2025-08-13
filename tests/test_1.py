import time

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.cart_page import Cart_page
from pages.filters_page import Filters_page
from pages.main_page import Main_page
from pages.place_order_page import Place_order_page
from pages.product_page import Product_page


'''Order creation and checkout test'''
def test_making_order():

    options = webdriver.ChromeOptions()
    options.add_experimental_option('detach', True)
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_experimental_option('excludeSwitches', ['enable-logging'])
    options.add_argument("--no-sandbox")
    options.add_argument("--guest")
    # options.add_argument("--headless")
    s = Service('C:\\Users\\user\\PycharmProjects\\resourse\\chromedriver.exe')

    driver = webdriver.Chrome(service=s, options=options)

    print('Start test')


    mp = Main_page(driver)
    mp.choosing_category()
    time.sleep(3)

    fp = Filters_page(driver)
    fp.set_filters()
    time.sleep(2)

    pp = Product_page(driver)
    pp.add_product()
    time.sleep(2)

    cp = Cart_page(driver)
    cp.order_confirmation()
    time.sleep(2)

    pop = Place_order_page(driver)
    pop.order_completion()
    time.sleep(2)

    time.sleep(5)
    print('Finish test')
    driver.quit()


