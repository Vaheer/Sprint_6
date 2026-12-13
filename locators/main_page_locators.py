from selenium.webdriver.common.by import By


class MainPageLocators:
    # Баннер куков
    COOKIE_BUTTON = (By.ID, "rcc-confirm-button")

    # Логотипы в шапке
    LOGO_SCOOTER = (By.XPATH, ".//a[contains(@class, 'Header_LogoScooter')]")
    LOGO_YANDEX = (By.XPATH, ".//a[contains(@class, 'Header_LogoYandex')]")

    # Кнопки "Заказать"
    ORDER_BUTTON_TOP = (By.XPATH, ".//div[contains(@class, 'Header_Nav')]/button[text()='Заказать']")
    ORDER_BUTTON_BOTTOM = (By.XPATH, ".//div[contains(@class, 'Home_FinishButton')]/button[text()='Заказать']")

    # Блок "Вопросы о важном" (шаблоны с подстановкой индекса 0..7)
    FAQ_QUESTION = (By.ID, "accordion__heading-{}")
    FAQ_ANSWER = (By.ID, "accordion__panel-{}")
    FAQ_SECTION = (By.XPATH, ".//div[contains(@class, 'Home_FAQ')]")