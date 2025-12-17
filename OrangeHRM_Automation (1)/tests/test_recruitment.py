import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from pages.admin_page import RecruitmentPage

@pytest.mark.usefixtures("driver")
class TestRecruitment:
    def setup_method(self):
        lp = LoginPage(self.driver)
        lp.load()
        lp.login("Admin", "admin123")

    def test_go_to_candidates(self):
        dp = DashboardPage(self.driver)
        dp.go_to_recruitment()
        rp = RecruitmentPage(self.driver)
        rp.go_to_candidates()
        assert "candidates" in self.driver.current_url.lower()

    def test_go_to_vacancies(self):
        dp = DashboardPage(self.driver)
        dp.go_to_recruitment()
        rp = RecruitmentPage(self.driver)
        rp.go_to_vacancies()
        assert "vacancies" in self.driver.current_url.lower()
