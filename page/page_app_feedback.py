from time import sleep
from base import log
from base.base import Base, Locators


class PageAppFeedback(Base):
    # 1. 点击底部菜单 - Profile
    def page_click_profile_tab(self):
        self.base_click(Locators.app_tab_profile)

    # 2. 点击 Contact Us (假设入口名称)
    def page_click_contact_us(self):
        self.base_click(Locators.app_profile_contact_us)

    # 3. 输入 Email
    def page_input_email(self, email):
        self.base_input(Locators.app_feedback_email_input, email)

    # 4. 输入 Issue
    def page_input_issue(self, issue):
        self.base_input(Locators.app_feedback_issue_input, issue)

    # 5. 点击 Send 按钮
    def page_click_send_btn(self):
        self.base_click(Locators.app_feedback_send_btn)

    # 6. 关闭弹窗 (如果需要)
    def page_close_modal(self):
        # 判断如果关闭按钮存在则点击
        if self.base_element_exist(Locators.app_feedback_close_btn):
            self.base_click(Locators.app_feedback_close_btn)

    # 7. 点击成功弹窗的 Get 按钮（会跳转到其他页面，需要重新回到 App）
    def page_click_success_get_btn(self):
        if self.base_element_exist(Locators.app_feedback_success_get_btn):
            self.base_click(Locators.app_feedback_success_get_btn)
            sleep(1)
            # 点击 Get 后会跳转，需要重新启动 App 或返回
            # 使用 driver.activate_app 重新激活 App
            try:
                self.driver.activate_app("com.mysoft.dailycash")
                sleep(1)
            except Exception as e:
                log.error(f"重新激活 App 失败: {e}")

    # 7. 判断是否在 Contact Us 页面 (通过某个唯一元素，如标题或Send按钮)
    def page_is_in_feedback_modal(self):
        return self.base_element_exist(Locators.app_feedback_send_btn)

    # 组合业务方法：提交反馈 (带导航逻辑)
    def page_submit_feedback(self, email, issue):
        log.info("开始执行提交反馈业务")

        # 智能导航：如果当前不在反馈弹窗中，尝试导航进入
        if not self.page_is_in_feedback_modal():
            try:
                # 假设 Profile tab 始终可见，先去 Profile
                self.page_click_profile_tab()
                sleep(1) # 等待页面切换
                self.page_click_contact_us()
                sleep(1) # 等待弹窗加载
            except Exception as e:
                log.error(f"导航到反馈页面失败: {e}")
                # 尝试直接继续，或者抛出异常

        # 输入信息
        self.page_input_email(email)
        self.page_input_issue(issue)

        # 提交
        self.page_click_send_btn()
