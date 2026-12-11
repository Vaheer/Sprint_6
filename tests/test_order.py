import allure
import pytest
from pages.main_page import MainPage
from pages.order_page import OrderPage
from urls import BASE_URL, DZEN_URL


ORDER_DATA = [
    (
        "top",
        "Олеся",
        "Зубарь",
        "Москва, ул. Тверская, д. 1",
        "Охотный Ряд",
        "+79991112233",
        "25",
        "сутки",
        "black",
        "Позвонить за 15 минут"
    ),
   (
        "bottom",
        "Иван",
        "Петров",
        "Москва, ул. Арбат, д. 10",
        "Черкизовская",
        "+79994445566",
        "28",
        "двое суток",
        "grey",
        "Код домофона 123"
    )
]


@allure.feature("Заказ самоката и навигация по логотипам")
class TestOrderFlow:
    @allure.title("Позитивный сценарий заказа самоката (точка входа: {entry_point})")
    @pytest.mark.parametrize(
        "entry_point, name, surname, address, metro, phone, day, period, color, comment",
        ORDER_DATA
    )
    def test_create_order_success(
        self, driver, entry_point, name, surname, address, metro, phone, day, period, color, comment
    ):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.accept_cookies()

        if entry_point == "top":
            main_page.click_order_button_top()
        else:
            main_page.click_order_button_bottom()

        order_page.fill_customer_info(name, surname, address, metro, phone)
        order_page.fill_rent_info(day, period, color, comment)
        order_page.confirm_order()

        assert order_page.is_order_success_modal_displayed()

    @allure.title("Переход на главную страницу Самоката при клике на логотип 'Самокат'")
    def test_click_scooter_logo_redirects_to_main_page(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button_top()
        main_page.click_scooter_logo()

        assert driver.current_url == BASE_URL

    @allure.title("Открытие главной страницы Дзена в новом окне при клике на логотип 'Яндекс'")
    def test_click_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)
        main_page.accept_cookies()
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()
        current_url = main_page.wait_for_url_contains(DZEN_URL)

        assert DZEN_URL in current_url