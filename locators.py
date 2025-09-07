from selenium.webdriver.common.by import By


class MainPageLocators:
    LOGO = By.XPATH, "//img[@alt='Wildberries']"
    SEARCH_LINE = By.ID, "searchInput"
    PRODUCT_SEARCH = By.ID, "applySearchBtn"
    CATALOG = By.XPATH, "//button[@aria-label='Навигация по сайту']"
    WINDOW_CATALOG_ACTIVE = By.XPATH, "//div[contains(@class, 'menu-burger--active')]"
    WINDOW_CATALOG_NOT_ACTIVE = By.XPATH, "//div[@class='menu-burger j-menu-burger']"
    ADDRESSES = By.XPATH, "//div[@class='navbar-pc__item j-item-addresses']"
    FIND_BY_PHOTO = By.ID, "searchByImageFormAbNew"
    LOGIN = By.XPATH, "//a[@data-wba-header-name='Login']"
    BASKET = By.XPATH, "//a[@data-wba-header-name='Cart']"
    WILDBERRIES = By.XPATH, "//img[@alt='Wildberries']"
    LOGIN_WITH_NUMBER = By.XPATH, "//h2[@class='signInTitle--k6r6Z' and text()='Войти или создать профиль']"
    WINDOW_LOGIN = By.ID, "spaAuthForm"
    WINDOW_LOGIN_1 = By.XPATH, "//div[@class='wrapper--AyYEL']"
    BUTTON_LOGIN = By.XPATH, "//button[@type='button' and text()='Получить код']"


class ProductPageLocators:
    PRODUCT_NAME = By.XPATH, "//h1[@class='productTitle--J2W7I' and text()='Видеокарта PCI-E 5.0 RTX5090']"
    FAVORITES_BUTTON = By.XPATH, "//button[@data-jsv='#1228^/1228^' and text()=' В избранное ']"
    FAVORITES = By.XPATH, "//div[@class='toPoned--mnQNL']"
    ADD_TO_BASKET = By.XPATH, "//div[@class='productPageAside--k2l7R']//button[@class='orderButton--rZWRd btn-main' and @aria-label='Добавить в корзину']"
    GO_TO_BASKET = By.XPATH, "//div[@class='productPageAside--k2l7R']//button[@class='orderButton--rZWRd btn-base' and @aria-label='Перейти в корзину']"
    CHARACTERISTICS = By.XPATH, "//button[@class='btnDetail--im7UR' and text()='Характеристики и описание']"
    WINDOW_CHARACTERISTICS = By.ID, ":r6f:"
    WINDOW_CHARACTERISTICS_BASKET = By.XPATH, "//div[@class='orderButtonsWrapper--THBbz']/button[@class='orderButton--rZWRd orderButtonMini--Ahh1y btn-main' and text()='В корзину']"
    WINDOW_CHARACTERISTICS_CLOSE = By.XPATH, "//button[@aria-label='Close']"
    ONE_PRODUCT = By.XPATH, "//div[@class='accordion__goods-count' and text()='1 товар']"
    DIGITAL_PRODUCTS = By.XPATH, "//a[contains(@class, 'main-list-link--62813') and text()='Цифровые товары']"
    QUANTITY_OF_PRODUCTS = By.XPATH, "//div[@class='accordion__goods-count']"


    # $x("//div[@class='accordion__goods-count']")