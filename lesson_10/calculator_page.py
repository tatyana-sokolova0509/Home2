import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CalculatorPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.delay_input = (By.ID, "delay")
        self.locators = [(By.XPATH, "//span[text()='7']"),
                         (By.XPATH, "//span[text()='+']"),
                         (By.XPATH, "//span[text()='8']"),
                         (By.XPATH, "//span[text()='=']")
                         ]
        self.result = (By.CLASS_NAME, "screen")

    @allure.step("Открыть страницу калькулятора")
    def open(self) -> None:
        """
        Открывает страницу калькулятора
        https://bonigarcia.dev/selenium-webdriver-java/slow-calculator.html
        """
        self.driver.get(
            "https://bonigarcia.dev/selenium-webdriver-java/"
            "slow-calculator.html")

    @allure.step("Ввести кол-во секунд {value} для ожидания результата ")
    def type_value(self, value: int) -> None:
        """
        Принимает параметр value - количество секунд,
        которое нужно подождать, прежде чем получить результат.
        Вводит этот параметр в поле ввода.
        """
        delay_input = self.wait.until(
            EC.element_to_be_clickable(self.delay_input))
        delay_input.clear()
        delay_input.send_keys(value)

    @allure.step("Нажать последовательно кнопки калькулятора 7 + 8 =")
    def press_buttons(self) -> None:
        """
        Нажимает последовательно кнопки калькулятора 7 + 8 ="
        """
        for locator in self.locators:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()

    @allure.step("Получить результат математической операции")
    def check_result(self) -> str:
        """
        Возвращает результат математической операции, после ожидания
        """
        WebDriverWait(self.driver, 45).until(
            EC.text_to_be_present_in_element(self.result, "15"))
        res = self.driver.find_element(*self.result).text
        return res
