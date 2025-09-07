import allure
from pages.base_page import BasePage
from locators import MainPageLocators
from urls import MAIN_URL, DELIVERY_URL, BASKET_URL


class ProductPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)