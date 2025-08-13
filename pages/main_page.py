from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base.base_class import Base

class Main_page(Base):


    url = "https://petrovich.ru/"

    def __init__(self, driver):
        super().__init__(driver)
        self.driver = driver


    # Locators
    catalog_button = "//button[@data-test='catalog-button']"
    category_button = "(//a[@href='/catalog/13381/'])[2]"
    section_button = "//a[@href='/catalog/10537/']"

    # Getters

    def get_catalog_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.catalog_button)))

    def get_category_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.category_button)))

    def get_section_button(self):
        return WebDriverWait(self.driver, 30).until(EC.element_to_be_clickable((By.XPATH, self.section_button)))


    #Actions

    def click_catalog_button(self):
        self.get_catalog_button().click()
        print('Click catalog button')

    def hover_category_button(self):
        self.action_move_to_element(self.get_category_button(), self.driver)
        print('Hover category button')

    def click_section_buttonn(self):
        self.get_section_button().click()
        print('Click section button')


    #Methods


    '''Method move to catalog'''
    def choosing_category(self):
        self.driver.get(self.url)
        self.driver.maximize_window()
        self.get_current_url()
        self.click_catalog_button()
        self.hover_category_button()
        self.click_section_buttonn()
        self.assert_url('https://petrovich.ru/catalog/10537/')



