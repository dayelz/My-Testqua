import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager


# ================= FIXTURE =================
@pytest.fixture
def driver():
    """
    Pytest fixture to initialize the Chrome WebDriver.
    """
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    time.sleep(2)
    driver.quit()


# ================= HELPER FUNCTION =================
def login(driver):
    """
    Helper function to perform login.
    """
    wait = WebDriverWait(driver, 30)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )


# ================= TEST CASES =================

def test_login_form_fill_up(driver):
    wait = WebDriverWait(driver, 30)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("admin123")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    assert wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )


def test_invalid_login(driver):
    wait = WebDriverWait(driver, 30)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("wrongpassword")
    driver.find_element(By.XPATH, "//button[@type='submit']").click()

    assert wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )


def test_empty_login(driver):
    wait = WebDriverWait(driver, 30)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    ).click()

    assert wait.until(EC.presence_of_element_located((By.NAME, "username")))
    assert wait.until(EC.presence_of_element_located((By.NAME, "password")))


def test_logout(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "oxd-userdropdown-tab"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Logout']"))
    ).click()

    assert wait.until(
        EC.visibility_of_element_located((By.NAME, "username"))
    )


def test_profile_dropdown_ui(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.CLASS_NAME, "oxd-userdropdown-tab"))
    ).click()

    menu_items = wait.until(
        EC.presence_of_all_elements_located((By.CLASS_NAME, "oxd-userdropdown-link"))
    )

    assert len(menu_items) > 0


def test_candidates_page_ui(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    assert wait.until(
        EC.visibility_of_element_located((By.XPATH, "//a[text()='Candidates']"))
    )


def test_view_candidate_details(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    rows = wait.until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
        )
    )

    if rows:
        rows[0].click()
        assert wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "oxd-text--h6"))
        )


def test_vacancies_page_ui(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Vacancies']"))
    ).click()

    table = wait.until(
        EC.presence_of_element_located((By.CLASS_NAME, "oxd-table"))
    )

    assert table.is_displayed()


# ================= DASHBOARD TEST =================

def test_dashboard_ui_elements(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    dashboard_header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Dashboard']"))
    )

    quick_launch = wait.until(
        EC.presence_of_element_located((By.XPATH, "//p[text()='Quick Launch']"))
    )

    assert dashboard_header.is_displayed()
    assert quick_launch.is_displayed()


def test_sidebar_menu_visible(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    sidebar = wait.until(
        EC.visibility_of_element_located((By.CLASS_NAME, "oxd-sidepanel"))
    )

    assert sidebar.is_displayed()


def test_my_info_page_navigation(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='My Info']"))
    ).click()

    header = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//h6[text()='Personal Details']"))
    )

    assert header.is_displayed()


def test_candidate_list_loads(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    rows = wait.until(
        EC.presence_of_all_elements_located(
            (By.XPATH, "//div[@class='oxd-table-body']//div[@role='row']")
        )
    )

    assert rows is not None


def test_vacancies_search_button(driver):
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Vacancies']"))
    ).click()

    search_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[@type='submit']"))
    )

    assert search_btn.is_enabled()


def test_page_title_after_login(driver):
    login(driver)
    assert "OrangeHRM" in driver.title


# ================= NEW TEST CASE =================

def test_add_candidate_button_visible(driver):
    """
    Verify Add Candidate button is visible in Recruitment > Candidates
    """
    wait = WebDriverWait(driver, 30)
    login(driver)

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    ).click()

    wait.until(
        EC.element_to_be_clickable((By.XPATH, "//a[text()='Candidates']"))
    ).click()

    add_button = wait.until(
        EC.visibility_of_element_located(
            (By.XPATH, "//button[.//i[contains(@class,'bi-plus')]]")
        )
    )

    assert add_button.is_displayed()
