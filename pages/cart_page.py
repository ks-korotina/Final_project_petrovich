import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Cart_page(Base):

    title_product = 'Бочка для жидкостей ЗТИ Л-ринг (L-ring) 227 л полиэтиленовая две горловины'
    id = "984097"


    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver



    # Locators
    cart_button = "//a[@data-test='cart-link']"
    product_name_cart = "//span[@data-test='product-title']"
    product_id_cart = "//p[@data-test='product-code']"
    order_button = "//button[@data-test='order-button']"




    # Getters

    def get_cart_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.cart_button)))

    def get_product_name_cart(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.product_name_cart)))

    def get_product_id_cart(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.product_id_cart)))

    def get_order_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.order_button)))


    #Actions


    def click_cart_button(self):
        self.get_cart_button().click()
        print('Click cart button')

    def check_product_name_cart(self):
        self.assert_word(self.get_product_name_cart(), self.title_product)
        print('Check product name')

    def check_product_id_cart(self):
        self.assert_word(self.get_product_id_cart(), self.id)
        print('Check product id')

    def click_order_button(self):
        self.get_order_button().click()
        print('Click order button')

    #Methods

    '''Method checking product in cart'''
    def order_confirmation(self):
        self.click_cart_button()
        self.check_product_name_cart()
        self.check_product_id_cart()
        self.click_order_button()
        self.assert_url('https://petrovich.ru/cart/order/fiz/delivery/')
