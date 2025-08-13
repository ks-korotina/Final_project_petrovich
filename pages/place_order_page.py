import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Place_order_page(Base):

    email = 'test@mail.ru'
    name = 'Ivanov Ivan'
    tel = '+79999999999'
    finish = 'Заказ'

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver



    # Locators
    pickup_button = "//div[@data-test='pickup-tab']"
    pick_up_point = "(//label[@class='base_one_label'])[1]" #здесь используется первый элемент списка, так как элементы будут отличаться взависимости от геопозиции пользователя
    payment_method_in_store = "(//button[@class='ButtonStyled-sc-1tl4f zTEZf button-toggle'])[2]"
    email_field = "//label[@for='pt-input-id-1']"
    name_field ="//label[@for='pt-input-id-2']"
    phone_number_field = "//label[@for='pt-input-id-3']"
    make_order_button = "//button[@data-test='confirm-order-btn']"
    finish_order = "//p[@data-test='order-number-text']"





    # Getters

    def get_pickup_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.pickup_button)))

    def get_pick_up_point(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.pick_up_point)))

    def get_payment_method_in_store(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.payment_method_in_store)))

    def get_email_field(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.email_field)))

    def get_name_field(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.name_field)))

    def get_phone_number_field(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.phone_number_field)))

    def get_make_order_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.make_order_button)))

    def get_finish_order(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.finish_order)))




    #Actions


    def click_pickup_button(self):
        self.get_pickup_button().click()
        print('Click pickup button')

    def click_pick_up_point(self):
        self.get_pick_up_point().click()
        print('Click pick up point')

    def click_payment_method_in_store(self):
        self.get_payment_method_in_store().click()
        print('Click payment method in store')

    def input_email_field(self, email_field):
        self.get_email_field().send_keys(email_field)
        print('Input email field')

    def input_name_field(self, name_field):
        self.get_name_field().send_keys(name_field)
        print('Input name field')

    def input_phone_number_field(self, phone_number_field):
        self.get_phone_number_field().send_keys(phone_number_field)
        print('Input phone number field')


    def click_make_order_button(self):
        self.get_make_order_button().click()
        print('Click make order button')
        time.sleep(10)


    def check_finish_order(self):
        a = self.get_finish_order().text
        b = a.split()[0]
        assert b == self.finish
        print('Finish word good')
        print('Check finish order')



   #Methods

    '''Method order confirmation'''
    def order_completion(self):
        self.click_pickup_button()
        self.click_pick_up_point()
        self.click_payment_method_in_store()
        self.input_email_field(self.email)
        self.input_name_field(self.name)
        self.input_phone_number_field(self.tel)
        self.click_make_order_button()
        self.get_current_url()
        self.check_finish_order()

