import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators


class MainPage(BasePage):
    @allure.step("Принять куки, если баннер отображается")
    def accept_cookies(self):
        try:
            self.click_element(MainPageLocators.COOKIE_BUTTON)
        except Exception:
            pass

    @allure.step("Проскроллить до блока 'Вопросы о важном'")
    def scroll_to_faq(self):
        self.scroll_to_element(MainPageLocators.FAQ_SECTION)

    @allure.step("Кликнуть на вопрос FAQ под индексом {index}")
    def click_faq_question(self, index):
        locator = (MainPageLocators.FAQ_QUESTION[0], MainPageLocators.FAQ_QUESTION[1].format(index))
        self.scroll_to_element(locator)
        self.click_element(locator)

    @allure.step("Получить текст ответа FAQ под индексом {index}")
    def get_faq_answer_text(self, index):
        locator = (MainPageLocators.FAQ_ANSWER[0], MainPageLocators.FAQ_ANSWER[1].format(index))
        return self.get_element_text(locator)

    @allure.step("Нажать кнопку 'Заказать' в шапке страницы")
    def click_order_button_top(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_TOP)

    @allure.step("Нажать кнопку 'Заказать' внизу страницы")
    def click_order_button_bottom(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_BOTTOM)
        self.click_element(MainPageLocators.ORDER_BUTTON_BOTTOM)

    @allure.step("Нажать на логотип 'Самокат'")
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.LOGO_SCOOTER)

    @allure.step("Нажать на логотип 'Яндекс'")
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.LOGO_YANDEX)