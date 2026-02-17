# pages/base_page.py
class BasePage:
    def __init__(self, page):
        self.page = page

    def click_element(self, locator):
        self.page.wait_for_selector(locator)
        self.page.click(locator)
        