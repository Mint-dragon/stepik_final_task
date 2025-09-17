import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
import json
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service


@pytest.fixture
def browser():
    options = Options()
    options.add_argument("--incognito")
    service = Service(executable_path=r"E:\autotests\stepik_final_task\chromedriver.exe")
    browser = webdriver.Chrome(service=service, options=options)
    yield browser
    browser.quit()

@pytest.fixture(scope="function")
def language():
    return "en"  # значение по умолчанию


@pytest.fixture(scope="session")
def load_config():
    # Открываем файл с конфигом в режиме чтения
    with open('config.json', 'r') as config_file:
        # С помощью библиотеки json читаем и возвращаем результат
        config = json.load(config_file)
        return config


@pytest.fixture(scope="function")
def reset_step_state(browser):
    # Возвращает функцию, которая сбрасывает состояние шага: клик "Решить снова", ожидание кнопки "Отправить", очистка textarea
    def _reset():
        try:
            again_buttons = browser.find_elements(By.CSS_SELECTOR, ".again-btn")
            for btn in again_buttons:
                if btn.is_displayed() and btn.is_enabled():
                    btn.click()
                    break

            try:
                WebDriverWait(browser, 10).until(
                    EC.element_to_be_clickable((By.CLASS_NAME, "submit-submission"))
                )
            except TimeoutException:
                pass

            try:
                WebDriverWait(browser, 10).until(
                    EC.visibility_of_element_located((By.TAG_NAME, "textarea"))
                )
            except TimeoutException:
                pass

            textareas = browser.find_elements(By.TAG_NAME, "textarea")
            for element in textareas:
                try:
                    element.clear()
                except StaleElementReferenceException:
                    pass
        except Exception:

            pass
    return _reset
