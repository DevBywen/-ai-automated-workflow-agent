import unittest

from parameterized import parameterized

from base import log
from base.base import Locators
from page.page_app_feedback import PageAppFeedback
from util import read_json, GetDriver
from env_config import EnvConfig

# 璇诲彇 play_rewards 鍖呯殑娴嬭瘯鏁版嵁
_config = EnvConfig()
_data_path = _config.get_data_path("feedback.json")


class TestAppFeedback(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.driver = GetDriver.get_app_driver()
        cls.feedback_page = PageAppFeedback(cls.driver)

    @classmethod
    def tearDownClass(cls) -> None:
        if cls.driver:
            pass

    def setUp(self) -> None:
        try:
            self.feedback_page.base_clear_logcat()
        except:
            pass

    def tearDown(self) -> None:
        pass

    # read_json 传入绝对路径，读取通用的数据
    @parameterized.expand(read_json(_data_path, "feedback"))
    def test_submit_feedback(self, email, issue, expect_toast):
        log.info(f"正在执行测试用例: Email={email}, Issue={issue}")
        try:
            self.feedback_page.page_submit_feedback(email, issue)

            if expect_toast:
                log.info(f"正在校验预期结果: {expect_toast}")

                is_toast_exist = self.feedback_page.base_is_toast_exist(expect_toast, timeout=5)

                if is_toast_exist:
                    log.info(f"Toast 校验通过: {expect_toast}")
                    self.assertTrue(True)
                else:
                    has_success_modal = self.feedback_page.base_element_exist(
                        Locators.app_feedback_success_get_btn
                    )
                    if has_success_modal:
                        log.info("检测到成功弹窗，反馈提交成功")
                        self.assertTrue(True)
                        self.feedback_page.page_click_success_get_btn()
                    else:
                        self.feedback_page.base_get_img()
                        self.fail(f"预期 Toast '{expect_toast}' 未出现，也未检测到成功弹窗")

        except Exception as e:
            log.error(f"测试执行失败: {e}")
            self.feedback_page.base_get_img()
            try:
                from time import sleep
                self.feedback_page.page_click_success_get_btn()
                sleep(0.5)
                self.feedback_page.page_close_modal()
            except:
                pass
            raise