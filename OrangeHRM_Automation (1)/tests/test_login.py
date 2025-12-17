import pytest
from pages.login_page import LoginPage

@pytest.mark.usefixtures("driver")
class TestLogin:
    def test_valid_login(self):
        lp = LoginPage(self.driver)
        lp.load()
        lp.login("Admin", "admin123")
        assert "dashboard" in self.driver.current_url.lower()
