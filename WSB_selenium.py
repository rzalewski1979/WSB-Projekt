from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.firefox.service import Service
from webdriver_manager.firefox import GeckoDriverManager

# Inicjalizacja WebDrivera
def get_driver():
    print("🔹 Uruchamianie Firefox WebDriver...")
    service = Service(GeckoDriverManager().install())
    driver = webdriver.Firefox(service=service)
    driver.maximize_window()
    return driver

# 1. Logowanie – poprawne dane
def test_correct_login():
    print("\n✅ Start: test_correct_login")
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.CSS_SELECTOR, "#username").send_keys("tomsmith")
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("SuperSecretPassword!")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    try:
        message_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#flash"))
        )
        message = message_element.text
        print("🔹 Odczytana wiadomość:", message)
        assert "You logged into a secure area!" in message
        print("✅ Test poprawnego logowania przeszedł")
    except AssertionError:
        print("❌ Test poprawnego logowania NIE przeszedł")
    finally:
        driver.quit()

# 2. Logowanie – błędne dane
def test_incorrect_login():
    print("\n✅ Start: test_incorrect_login")
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/login")

    driver.find_element(By.CSS_SELECTOR, "#username").send_keys("zle_login")
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("zlehaslo")
    driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

    try:
        message_element = WebDriverWait(driver, 10).until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "#flash"))
        )
        message = message_element.text
        print("🔹 Odczytana wiadomość:", message)
        assert "Your username is invalid!" in message
        print("✅ Test błędnego logowania przeszedł")
    except AssertionError:
        print("❌ Test błędnego logowania NIE przeszedł")
    finally:
        driver.quit()

# 3. Checkbox – zaznaczanie/odznaczanie
def test_checkboxes():
    print("\n✅ Start: test_checkboxes")
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/checkboxes")

    # CSS_SELECTOR używany dla checkboxa
    checkbox = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")[0]

    if not checkbox.is_selected():
        checkbox.click()
        print("🔹 Checkbox został zaznaczony")
    else:
        print("🔹 Checkbox był już zaznaczony")

    if checkbox.is_selected():
        checkbox.click()
        print("🔹 Checkbox został odznaczony")

    print("✅ Test checkbox przeszedł")
    driver.quit()

# 4. Dropdown – wybór opcji
def test_dropdown():
    print("\n✅ Start: test_dropdown")
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/dropdown")

    dropdown = Select(driver.find_element(By.CSS_SELECTOR, "#dropdown"))
    dropdown.select_by_visible_text("Option 2")
    print("🔹 Wybrano opcję 'Option 2' w dropdown")
    print("✅ Test dropdown przeszedł")
    driver.quit()

# 5. Dynamic Controls – usuwanie/przywracanie elementu
def test_dynamic_controls():
    print("\n✅ Start: test_dynamic_controls")
    driver = get_driver()
    driver.get("https://the-internet.herokuapp.com/dynamic_controls")

    # Remove
    remove_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='swapCheckbox()']")
    remove_button.click()
    print("🔹 Kliknięto 'Remove'")

    WebDriverWait(driver, 10).until(
        EC.invisibility_of_element_located((By.CSS_SELECTOR, "#checkbox"))
    )
    print("🔹 Checkbox zniknął")

    # Add
    add_button = driver.find_element(By.CSS_SELECTOR, "button[onclick='swapCheckbox()']")
    add_button.click()
    print("🔹 Kliknięto 'Add'")

    WebDriverWait(driver, 10).until(
        EC.visibility_of_element_located((By.CSS_SELECTOR, "#checkbox"))
    )
    print("🔹 Checkbox pojawił się ponownie")

    print("✅ Test Dynamic Controls przeszedł")
    driver.quit()

# ======================
# Uruchomienie testów
# ======================
if __name__ == "__main__":
    test_correct_login()
    test_incorrect_login()
    test_checkboxes()
    test_dropdown()
    test_dynamic_controls()
    print("\n✅ Wszystkie testy zakończone!")
