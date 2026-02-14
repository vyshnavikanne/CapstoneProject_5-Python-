import pytest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

@pytest.fixture
def browser():
    driver = webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()


def test_search_and_open_theme(browser):
    wait = WebDriverWait(browser, 20)
    theme_name = "Twenty Twenty-Five"

    # 1️⃣ Open homepage
    browser.get("https://wordpress.org/")
    assert "WordPress.org" in browser.title
    print(f"✓ Homepage title verified: {browser.title}")

    # 2️⃣ Hover Extend → click Themes
    extend_menu = wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='Extend']")))
    ActionChains(browser).move_to_element(extend_menu).perform()
    themes_link = wait.until(EC.element_to_be_clickable((By.LINK_TEXT, "Themes")))
    themes_link.click()
    print("✓ Navigated to Themes page")

    # 3️⃣ Wait for search input to be visible
    search_input = wait.until(EC.visibility_of_element_located((By.ID, "wp-block-search__input-8")))

    # 4️⃣ Type theme name and press ENTER
    search_input.clear()
    search_input.send_keys(theme_name)
    search_input.send_keys(Keys.ENTER)
    print(f"✓ Searched for theme: {theme_name}")

    # 5️⃣ Wait for theme card to appear and click it
    theme_card_xpath = f"//h2[contains(text(), '{theme_name}')]"
    theme_card = wait.until(EC.element_to_be_clickable((By.XPATH, theme_card_xpath)))
    browser.execute_script("arguments[0].scrollIntoView({block:'center'});", theme_card)
    theme_card.click()
    print(f"✓ Opened theme page for: {theme_name}")

    # 6️⃣ Verify theme page title
    theme_title_h1 = wait.until(EC.visibility_of_element_located((By.XPATH, "//h1")))
    assert theme_name in theme_title_h1.text
    print(f"✓ Theme page title verified: {theme_title_h1.text}")
    print("\n✓ Test completed successfully!")