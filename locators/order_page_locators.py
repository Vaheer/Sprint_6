from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Шаг 1: Для кого самокат
    NAME_INPUT = (By.XPATH, ".//input[@placeholder='* Имя']")
    SURNAME_INPUT = (By.XPATH, ".//input[@placeholder='* Фамилия']")
    ADDRESS_INPUT = (By.XPATH, ".//input[@placeholder='* Адрес: куда привезти заказ']")
    METRO_INPUT = (By.XPATH, ".//input[@placeholder='* Станция метро']")
    METRO_OPTION = (By.XPATH, ".//div[text()='{}']/parent::button")
    PHONE_INPUT = (By.XPATH, ".//input[@placeholder='* Телефон: на него позвонит курьер']")
    NEXT_BUTTON = (By.XPATH, ".//button[text()='Далее']")

    # Шаг 2: Про аренду
    DATE_INPUT = (By.XPATH, ".//input[@placeholder='* Когда привезти самокат']")
    DATE_CALENDAR_DAY = (By.XPATH, ".//div[contains(@class, 'react-datepicker__day') and text()='{}']")
    RENTAL_PERIOD_FIELD = (By.XPATH, ".//div[text()='* Срок аренды']")
    RENTAL_PERIOD_OPTION = (By.XPATH, ".//div[@class='Dropdown-menu']/div[text()='{}']")
    COLOR_CHECKBOX = (By.ID, "{}")  # 'black' или 'grey'
    COMMENT_INPUT = (By.XPATH, ".//input[@placeholder='Комментарий для курьера']")
    ORDER_SUBMIT_BUTTON = (By.XPATH, ".//div[contains(@class, 'Order_Buttons')]/button[text()='Заказать']")

    # Модальное окно подтверждения и успешного заказа
    CONFIRM_YES_BUTTON = (By.XPATH, ".//button[text()='Да']")
    ORDER_SUCCESS_MODAL = (By.XPATH, ".//div[contains(@class, 'Order_ModalHeader') and contains(text(), 'Заказ оформлен')]")