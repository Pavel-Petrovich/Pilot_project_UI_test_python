import allure
from pages.base_page import BasePage
from locators import MainPageLocators
from locators import ProductPageLocators
from urls import MAIN_URL, DELIVERY_URL, BASKET_URL, DIGITAL_URL
from data import ARTICLE_5090, PRODUCT_5090, ONE_PRODUCT


class MainPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step('Дождаться кликабельности кнопки "Каталог"')
    def wait_for_click_catalog(self):
        self.wait_for_click_element(MainPageLocators.CATALOG)

    @allure.step('Кликнуть кнопку "Каталог"')
    def click_button_catalog(self):
        self.click_page_element(MainPageLocators.CATALOG)

    @allure.step('Проверка появления всплывающего окна "Каталог"')
    def checking_if_a_pop_up_window_appears(self):
        element = self.find_element(MainPageLocators.WINDOW_CATALOG_ACTIVE)
        return element.is_displayed()

    @allure.step('Проверка закрытия всплывающего окна "Каталог"')
    def checking_if_a_pop_up_window_is_closed(self):
        return self.find_element(MainPageLocators.WINDOW_CATALOG_NOT_ACTIVE)


    @allure.step('Дождаться кликабельности кнопки "Адреса"')
    def wait_for_click_addresses(self):
        self.wait_for_click_element(MainPageLocators.ADDRESSES)

    @allure.step('Кликнуть кнопку "Адреса"')
    def click_button_addresses(self):
        self.click_page_element(MainPageLocators.ADDRESSES)

    @allure.step('Проверка перехода на страницу "Доставка"')
    def checking_the_transition_to_the_delivery_page(self):
        return self.check_to_url() in DELIVERY_URL


    @allure.step('Дождаться кликабельности кнопки "Войти"')
    def wait_for_click_login(self):
        self.wait_for_click_element(MainPageLocators.LOGIN)

    @allure.step('Кликнуть кнопку "Войти"')
    def click_button_login(self):
        self.click_page_element(MainPageLocators.LOGIN)

    @allure.step('Проверка появления окна "Войти под номером"')
    def checking_the_appearance_of_the_login_by_number_window(self):
        return self.is_element_visible(MainPageLocators.BUTTON_LOGIN)


    @allure.step('Дождаться кликабельности кнопки "Корзина"')
    def wait_for_click_basket(self):
        self.wait_for_click_element(MainPageLocators.BASKET)

    @allure.step('Кликнуть кнопку "Корзина"')
    def click_button_basket(self):
        self.click_page_element(MainPageLocators.BASKET)

    @allure.step('Проверка перехода на страницу "Корзина"')
    def checking_the_transition_to_the_basket_page(self):
        return self.check_to_url() in BASKET_URL


    @allure.step('Дождаться кликабельности кнопки "Wildberries"')
    def wait_for_click_wb(self):
        self.wait_for_click_element(MainPageLocators.WILDBERRIES)

    @allure.step('Кликнуть кнопку "Wildberries"')
    def click_button_wb(self):
        self.click_page_element(MainPageLocators.WILDBERRIES)

    @allure.step('Проверка перехода на главную страницу')
    def checking_the_transition_to_the_wb_page(self):
        return self.check_to_url() in MAIN_URL


    @allure.step('Дождаться видимости окна "Каталог"')
    def wait_for_window_to_be_visible_catalog(self):
        self.wait_for_element(MainPageLocators.WINDOW_CATALOG_ACTIVE)

    @allure.step('Скролл "Каталог" до "Цифровые товары"')
    def scroll_to_digital_products(self):
        self.scroll_to_element(ProductPageLocators.DIGITAL_PRODUCTS)

    @allure.step('Кликнуть кнопку "Цифровые товары"')
    def click_button_digital_products(self):
        self.click_page_element(ProductPageLocators.DIGITAL_PRODUCTS)

    @allure.step('Проверка перехода на страницу "Цифровые товары"')
    def checking_the_transition_to_the_digital_products_page(self):
        return self.check_to_url() in DIGITAL_URL


    @allure.step('Ввод в поисковую строку артикула товара')
    def enter_in_search_string_product_article_number(self):
        self.write_text(MainPageLocators.SEARCH_LINE, ARTICLE_5090)

    @allure.step('Дождаться кликабельности кнопки "Поиск товара"')
    def wait_for_click_product_search(self):
        self.wait_for_click_element(MainPageLocators.PRODUCT_SEARCH)

    @allure.step('Кликнуть кнопку "Поиск товара"')
    def click_button_product_search(self):
        self.click_page_element(MainPageLocators.PRODUCT_SEARCH)

    @allure.step('Дождаться видимости наименования товара "Видеокарта PCI-E 5.0 RTX5090"')
    def wait_for_product_to_be_visible_video_card(self):
        self.wait_for_element(ProductPageLocators.PRODUCT_NAME)

    @allure.step('Проверка перехода на страницу товара "Видеокарта PCI-E 5.0 RTX5090"')
    def checking_the_transition_to_the_video_card(self):
        element = self.element_text_output(ProductPageLocators.PRODUCT_NAME)
        return element == PRODUCT_5090

    @allure.step('Дождаться кликабельности кнопки "Добавить в корзину"')
    def wait_for_click_add_to_basket(self):
        self.wait_for_click_element(ProductPageLocators.ADD_TO_BASKET)

    @allure.step('Кликнуть кнопку "Добавить в корзину"')
    def click_button_add_to_basket(self):
        self.click_page_element(ProductPageLocators.ADD_TO_BASKET)

    @allure.step('Дождаться кликабельности кнопки "Перейти в корзину"')
    def wait_for_click_go_to_basket(self):
        self.wait_for_click_element(ProductPageLocators.GO_TO_BASKET)

    @allure.step('Кликнуть кнопку "Перейти в корзину"')
    def click_button_go_to_basket(self):
        self.click_page_element(ProductPageLocators.GO_TO_BASKET)

    @allure.step('Проверка добавления одного товара в корзину')
    def check_adding_one_item_to_basket(self):
        element = self.element_text_output(ProductPageLocators.QUANTITY_OF_PRODUCTS)
        return element == ONE_PRODUCT