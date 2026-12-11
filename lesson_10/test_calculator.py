import allure
from calculator_page import CalculatorPage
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


@allure.severity("CRITICAL")
@allure.feature("WAIT")
@allure.title("Калькулятор выдает верный ответ после ожидания")
@allure.description("Проверка появления результата математической "
                    "операции 7+8 после ожидания 45 сек. Ожидаемый результат: "
                    "ответ появляется после 45 секунд и равен 15")
def test_calculator(driver):
    page = CalculatorPage(driver)
    page.open()
    page.type_value(45)
    page.press_buttons()
    res = page.check_result()
    with allure.step("Сравнение ответа калькулятора с верным"):
        assert res == "15"
