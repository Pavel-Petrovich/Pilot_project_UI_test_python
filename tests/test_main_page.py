import allure
import pytest

@allure.feature("Главная страница")
class TestMainPage:

    @allure.title("Проверка работы кнопки 'Каталог' (открытие)")
    @allure.description('Дождаться кликабельности кнопки "Каталог", кликнуть кнопку "Каталог", '
                        'Проверка появления всплывающего окна "Каталог"')
    def test_work_window_catalog(self, driver, main_page):
        main_page.wait_for_click_catalog()
        main_page.click_button_catalog()
        assert main_page.checking_if_a_pop_up_window_appears()

    @allure.title("Проверка работы кнопки 'Каталог' (закрытие)")
    @allure.description('Дождаться кликабельности кнопки "Каталог", кликнуть кнопку "Каталог", '
                        'Проверка появления всплывающего окна "Каталог", кликнуть кнопку "Каталог", '
                        'Проверка закрытия всплывающего окна "Каталог"')
    def test_work_close_window_catalog(self, driver, main_page):
        main_page.wait_for_click_catalog()
        main_page.click_button_catalog()
        assert main_page.checking_if_a_pop_up_window_appears()
        main_page.click_button_catalog()
        assert main_page.checking_if_a_pop_up_window_is_closed()

    @allure.title("Проверка работы кнопки 'Адреса'")
    @allure.description('Дождаться кликабельности кнопки "Адреса", Кликнуть кнопку "Адреса",'
                        'Проверка перехода на страницу "Доставка"')
    def test_work_button_addresses(self, driver, main_page):
        main_page.wait_for_click_addresses()
        main_page.click_button_addresses()
        assert main_page.checking_the_transition_to_the_delivery_page()

    @allure.title("Проверка работы кнопки 'Войти'")
    @allure.description('Дождаться кликабельности кнопки "Войти", Кликнуть кнопку "Войти", '
                        'Проверка появления окна "Войти под номером"')
    def test_work_button_login(self, driver, main_page):
        main_page.wait_for_click_login()
        main_page.click_button_login()
        assert main_page.checking_the_appearance_of_the_login_by_number_window()

    @allure.title("Проверка работы кнопки 'Корзина'")
    @allure.description('Дождаться кликабельности кнопки "Корзина", Кликнуть кнопку "Корзина", '
                        'Проверка перехода на страницу "Корзина"')
    def test_work_button_basket(self, driver, main_page):
        main_page.wait_for_click_basket()
        main_page.click_button_basket()
        assert main_page.checking_the_transition_to_the_basket_page()

    @allure.title("Проверка работы кнопки логотипа 'Wildberries'")
    @allure.description('Дождаться кликабельности кнопки "Адреса", Кликнуть кнопку "Адреса", '
                        'Дождаться кликабельности кнопки "Wildberries", Кликнуть кнопку "Wildberries", '
                        'Проверка перехода на главную страницу')
    def test_work_button_wb(self, driver, main_page):
        main_page.wait_for_click_addresses()
        main_page.click_button_addresses()
        main_page.wait_for_click_wb()
        main_page.click_button_wb()
        assert main_page.checking_the_transition_to_the_wb_page()

    @allure.title("Проверка работы кнопки логотипа 'Цифровые товары'")
    @allure.description('Дождаться кликабельности кнопки "Каталог", кликнуть кнопку "Каталог", '
                        'Дождаться видимости окна "Каталог", Скролл "Каталог" до "Цифровые товары", '
                        'Кликнуть кнопку "Цифровые товары", Проверка перехода на страницу "Цифровые товары"')
    def test_work_button_digital_products(self, driver, main_page):
        main_page.wait_for_click_catalog()
        main_page.click_button_catalog()
        main_page.wait_for_window_to_be_visible_catalog()
        main_page.scroll_to_digital_products()
        main_page.click_button_digital_products()
        assert main_page.checking_the_transition_to_the_digital_products_page()

    @allure.title("Проверка добавления товара в корзину")
    @allure.description('Дождаться кликабельности кнопки "Каталог", Ввод в поисковую строку артикула товара, '
                        'Дождаться кликабельности кнопки "Поиск товара", Кликнуть кнопку "Поиск товара", '
                        'Дождаться видимости наименования товара "Видеокарта PCI-E 5.0 RTX5090", '
                        'Проверка перехода на страницу товара "Видеокарта PCI-E 5.0 RTX5090", '
                        'Кликнуть кнопку "Добавить в корзину", Дождаться кликабельности кнопки "Перейти в корзину", '
                        'Кликнуть кнопку "Перейти в корзину", Проверка перехода на страницу "Корзина", '
                        'Проверка добавления одного товара в корзину')
    def test_work_adding_product_to_cart(self, driver, main_page):
        main_page.wait_for_click_catalog()
        main_page.enter_in_search_string_product_article_number()
        main_page.wait_for_click_product_search()
        main_page.click_button_product_search()
        main_page.wait_for_product_to_be_visible_video_card()
        assert main_page.checking_the_transition_to_the_video_card()
        main_page.click_button_add_to_basket()
        main_page.wait_for_click_go_to_basket()
        main_page.click_button_go_to_basket()
        assert main_page.checking_the_transition_to_the_basket_page
        assert main_page.check_adding_one_item_to_basket()