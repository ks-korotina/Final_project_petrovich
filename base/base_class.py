from datetime import datetime

from selenium.webdriver import ActionChains


class Base():
    def __init__(self, driver):
        self.driver = driver


    '''Method get current url'''
    def get_current_url(self):
        get_url = self.driver.current_url
        print('Current url ' + get_url)


    '''Method assert word'''

    def assert_word(self, word, result):
        value_word = word.text
        assert value_word == result
        print('Good value word')

    '''Method Screenshot'''

    def get_screenshot(self):
        now_date = datetime.now().strftime("%H.%M.%S-%Y.%m.%d")
        name_screenshot = 'screenshot' + now_date + '.png'
        self.driver.save_screenshot('C:\\Users\\user\\PycharmProjects\\\Project_petrovich\\screen\\' + name_screenshot)

    '''Method assert URL'''

    def assert_url(self, result):
        get_url = self.driver.current_url
        print(get_url)
        assert get_url == result
        print('Good value url')

    '''Method moving to element'''
    def action_move_to_element(self, element, driver):
        action = ActionChains(driver)
        action.move_to_element(element)
        action.perform()

    '''Method dragging element'''
    def action_drag_and_drop_by_offset(self, element, x_coords, y_coords, driver):
        action = ActionChains(driver)
        action.drag_and_drop_by_offset(element, x_coords, y_coords)
        action.pause(2).perform()
