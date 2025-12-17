# ================= IMPORTS =================
import pytest
import os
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
    options = Options()
    options.add_argument("--start-maximized")

    driver = webdriver.Chrome(
        service=Service(ChromeDriverManager().install()),
        options=options
    )

    yield driver
    time.sleep(2)   # ⏱ pause before closing browser
    driver.quit()


# ================= LOGIN FUNCTION =================
def login(driver):
    wait = WebDriverWait(driver, 15)

    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    time.sleep(2)   # ⏱ wait for page load

    wait.until(EC.visibility_of_element_located((By.NAME, "username"))).send_keys("Admin")
    time.sleep(1)   # ⏱ typing delay

    driver.find_element(By.NAME, "password").send_keys("admin123")
    time.sleep(1)

    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(3)   # ⏱ dashboard load

    # Wait for Recruitment menu to be visible
    wait.until(EC.visibility_of_element_located((By.XPATH, "//span[text()='Recruitment']")))


# ================= TEST CASE =================
def test_add_candidate(driver):
    wait = WebDriverWait(driver, 15)

    # Step 1: Login
    login(driver)

    # Step 2: Open Recruitment module
    recruitment_menu = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//span[text()='Recruitment']"))
    )
    recruitment_menu.click()
    time.sleep(2)   # ⏱ menu animation

    # Step 3: Click Add button
    add_btn = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='Add']"))
    )
    add_btn.click()
    time.sleep(2)   # ⏱ add form load

    # Step 4: Fill candidate details
    wait.until(EC.visibility_of_element_located((By.NAME, "firstName"))).send_keys("Daniel")
    time.sleep(1)

    driver.find_element(By.NAME, "lastName").send_keys("Hoylar")
    time.sleep(1)

    driver.find_element(
        By.XPATH, "//label[text()='Email']/../following-sibling::div/input"
    ).send_keys("daniel@test.com")
    time.sleep(1)

    # Step 5: Upload resume
    resume_path = os.path.abspath("resume.txt")

    if not os.path.exists(resume_path):
        with open(resume_path, "w") as f:
            f.write("Sample Resume")

    driver.find_element(By.XPATH, "//input[@type='file']").send_keys(resume_path)
    time.sleep(2)   # ⏱ upload delay

    # Step 6: Save candidate
    driver.find_element(By.XPATH, "//button[@type='submit']").click()
    time.sleep(3)   # ⏱ save processing

    # Step 7: Verify success message
    success = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//p[text()='Successfully Saved']"))
    )

    assert success.is_displayed()
