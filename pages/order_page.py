import allure
from pages.base_page import BasePage
from locators.order_page_locators import OrderPageLocators


class OrderPage(BasePage):
    @allure.step("Заполнить первую страницу формы заказа ('Для кого самокат')")
    def fill_customer_info(self, name, surname, address, metro, phone):
        self.enter_text(OrderPageLocators.NAME_INPUT, name)
        self.enter_text(OrderPageLocators.SURNAME_INPUT, surname)
        self.enter_text(OrderPageLocators.ADDRESS_INPUT, address)

        self.enter_text(OrderPageLocators.METRO_INPUT, metro)
        metro_locator = (OrderPageLocators.METRO_OPTION[0], OrderPageLocators.METRO_OPTION[1].format(metro))
        self.click_element(metro_locator)

        self.enter_text(OrderPageLocators.PHONE_INPUT, phone)
        self.click_element(OrderPageLocators.NEXT_BUTTON)

    @allure.step("Заполнить вторую страницу формы заказа ('Про аренду')")
    def fill_rent_info(self, day, period, color, comment):
        self.click_element(OrderPageLocators.DATE_INPUT)
        day_locator = (OrderPageLocators.DATE_CALENDAR_DAY[0], OrderPageLocators.DATE_CALENDAR_DAY[1].format(day))
        self.click_element(day_locator)

        self.click_element(OrderPageLocators.RENTAL_PERIOD_FIELD)
        period_locator = (OrderPageLocators.RENTAL_PERIOD_OPTION[0], OrderPageLocators.RENTAL_PERIOD_OPTION[1].format(period))
        self.click_element(period_locator)

        color_locator = (OrderPageLocators.COLOR_CHECKBOX[0], OrderPageLocators.COLOR_CHECKBOX[1].format(color))
        self.click_element(color_locator)

        self.enter_text(OrderPageLocators.COMMENT_INPUT, comment)
        self.click_element(OrderPageLocators.ORDER_SUBMIT_BUTTON)

    @allure.step("Подтвердить оформление заказа в модальном окне")
    def confirm_order(self):
        self.click_element(OrderPageLocators.CONFIRM_YES_BUTTON)

    @allure.step("Проверить отображение окна об успешном создании заказа")
    def is_order_success_modal_displayed(self):
        return self.find_visible_element(OrderPageLocators.ORDER_SUCCESS_MODAL).is_displayed()