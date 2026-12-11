import allure
from shop_page import ShopPage
from selenium import webdriver
import pytest


@pytest.fixture
def driver():
    """
    Фикстура создаёт Chrome WebDriver и закрывает его после теста.
    """
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.severity("BLOCKER")
@allure.feature("Checkout")
@allure.title("Итоговая сумма заказа корректна после оформления")
@allure.description("Проверка расчета итоговой суммы заказа после "
                    "подтверждения. Сценарий: добавить товары в корзину, "
                    "перейти к оформлению, заполнив данные доставки, "
                    "подтвердить заказ. Ожидаемый результат: итоговая сумма"
                    " в карточке заказа равна $58.29")
def test_shop(driver):
    page = ShopPage(driver)
    page.open()
    page.login()
    page.add_to_bucket()
    page.open_bucket()
    page.checkout()
    page.filled_form()
    total_sum = page.check_result()
    with allure.step("Сравнить итоговую сумму в карточке с верной - $58.29"):
        assert total_sum == "$58.29"
