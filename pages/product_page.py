import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Product_page(Base):

    title_product = 'Бочка для жидкостей ЗТИ Л-ринг (L-ring) 227 л полиэтиленовая две горловины'


    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver



    # Locators
    product_name = "//h1[@class=' title-lg']"
    product_number_plus = "(//button[@class='number-btn number-btn-plus'])[1]"
    add_to_cart_button = "//button[@data-test='add-to-cart-button']"


    # Getters

    def get_product_name(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.product_name)))

    def get_product_number_plus(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.product_number_plus)))

    def get_add_to_cart_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.add_to_cart_button)))

    #Actions

    def check_product_name(self):
        self.action_move_to_element(self.get_product_name(), self.driver)
        self.assert_word(self.get_product_name(), self.title_product)
        print('Check product name')

    def click_product_number_plus(self):
        self.get_product_number_plus().click()
        print('Click product number plus')

    def click_add_to_cart_button(self):
        self.get_add_to_cart_button().click()
        print('Click add to cart button')

    #Methods

    '''Method add to cart'''
    def add_product(self):
        self.check_product_name()
        self.click_product_number_plus()
        self.click_add_to_cart_button()
        self.get_screenshot()


