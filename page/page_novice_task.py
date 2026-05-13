from base.base import Base, Locators
from selenium.webdriver.common.by import By


class NoviceTaskLocators:
    """新手任务页面定位器"""

    TASK_1_CLAIM_BUTTON = (
        By.XPATH,
        "//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/"
        "android.view.View[2]/android.view.View[1]/android.view.View[2]/android.view.View/"
        "android.view.View[1]/android.view.View"
    )

    TASK_2_CLAIM_BUTTON = (
        By.XPATH,
        "//androidx.compose.ui.platform.ComposeView/android.view.View/android.view.View/"
        "android.view.View[2]/android.view.View[1]/android.view.View[2]/android.view.View/"
        "android.view.View[2]/android.view.View"
    )

    # 领取成功 Toast（匹配文案前缀，避免单引号 XPath 冲突）
    # 领取成功 Toast（Android Toast 必须用 android.widget.Toast 标签）
    toast_locator = (By.XPATH, "//android.widget.Toast[contains(@text, 'Great job!')]")


class PageNoviceTask(Base):
    """新手任务页面对象"""

    def __init__(self, driver):
        super().__init__(driver)
        self.locators = NoviceTaskLocators

    def click_task_1_claim_button(self):
        self.base_click(self.locators.TASK_1_CLAIM_BUTTON)

    def click_task_2_claim_button(self):
        self.base_click(self.locators.TASK_2_CLAIM_BUTTON)

    def is_task_1_claim_button_visible(self):
        return self.base_is_displayed(self.locators.TASK_1_CLAIM_BUTTON)

    def is_task_2_claim_button_visible(self):
        return self.base_is_displayed(self.locators.TASK_2_CLAIM_BUTTON)

    def is_claim_toast_visible(self):
        """检测领取成功 Toast，使用短轮询确保抓到"""
        from selenium.webdriver.support.ui import WebDriverWait
        from selenium.webdriver.support import expected_conditions as EC
        from base import log
        try:
            WebDriverWait(self.driver, 5, 0.1).until(
                EC.presence_of_element_located(self.locators.toast_locator)
            )
            log.info("Toast 检测成功")
            return True
        except:
            log.warning("Toast 未检测到")
            return False

    def refresh_page(self):
        from base import log
        log.info("正在刷新页面以更新任务进度")
        self.base_swipe(2)
        import time
        time.sleep(3)
