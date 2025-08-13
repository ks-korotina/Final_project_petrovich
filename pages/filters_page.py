import time

from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Filters_page(Base):


    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver


    # Locators
    filter_can_get_no_matter = "//label[contains(@class, 'checker-container')]//div[contains(text(), 'Неважно когда')]"
    filter_price_from = "//div[@class='rc-slider-handle rc-slider-handle-1' and @role='slider']"
    filter_price_up_to = "//div[contains(@class, 'rc-slider-handle-2') and @tabindex='0']"
    filter_rating_any = "//label[.//p[contains(text(), 'Любой')]]"
    button_volume_show_all = "(//a[@role='button']//span[contains(text(), 'Показать все')])[2]"
    filter_volume_227 = "//label[.//div[contains(text(), '227')]]"
    product_984097 = "//div[@data-item-code='984097']"

    # Getters

    def get_filter_can_get(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_can_get_no_matter)))

    def get_filter_price_from(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_price_from)))

    def get_filter_price_up_to(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_price_up_to)))

    def get_filter_rating_any(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_rating_any)))

    def get_button_volume_show_all(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.button_volume_show_all)))

    def get_filter_volume_227(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.filter_volume_227)))

    def get_product_984097(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.product_984097)))

    #Actions

    def click_filter_can_get(self):
        self.get_filter_can_get().click()
        print('Click filter can get')


    def set_filter_price_from(self):
        self.action_drag_and_drop_by_offset(self.get_filter_price_from(), 10, 0, self.driver)
        print('Set filter price from')

    def set_filter_price_up_to(self):
        self.action_drag_and_drop_by_offset(self.get_filter_price_up_to(), -10, 0, self.driver)
        print('Set filter price up to')

    def click_filter_rating_any(self):
        self.get_filter_rating_any().click()
        print('Click get filter rating any')

    def click_button_volume_show_all(self):
        self.get_button_volume_show_all().click()
        print('Click button volume show all')

    def click_filter_volume_227(self):
        self.get_filter_volume_227().click()
        print('Click filter volume 227')

    def click_product_984097(self):
        self.action_move_to_element(self.get_product_984097(), self.driver)
        self.get_product_984097().click()
        print('Click title product 984097')

    #Methods

    '''Method select filters and product'''
    def set_filters(self):
        self.click_filter_can_get()
        self.set_filter_price_from()
        self.set_filter_price_up_to()
        self.click_filter_rating_any()
        self.click_button_volume_show_all()
        self.click_filter_volume_227()
        self.click_product_984097()
        self.assert_url('https://petrovich.ru/product/984097/')
        self.get_screenshot()


