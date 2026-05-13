import os
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from base import log
from config import DIR_PATH
class Locators:
    """元素定位器集中管理类"""

    # 反馈模块元素定位
    # 底部菜单 - Profile
    app_tab_profile = By.XPATH, "//android.view.View[@content-desc='Profile']"

    # Contact Us
    app_profile_contact_us = By.XPATH, "//android.widget.ScrollView/android.view.View[4]"

    # Email输入框
    app_feedback_email_input = By.XPATH, "//*[contains(@text,'Email')]/following-sibling::*[1]"

    # Issue输入框
    app_feedback_issue_input = By.XPATH, "//*[contains(@text,'Issue')]/following-sibling::*[1]"

    # Send按钮
    app_feedback_send_btn = By.XPATH, "//android.widget.TextView[@text='Send']"

    # 关闭按钮
    app_feedback_close_btn = By.XPATH, "//android.widget.ImageView[@content-desc='Close dialog']"

    # 成功弹窗的 Get 按钮
    app_feedback_success_get_btn = By.XPATH, "//android.widget.TextView[@text='Get']"

    # 表单内的错误提示（黑色背景提示框）
    app_feedback_error_message = By.XPATH, "//android.view.View[contains(@content-desc, 'Please') or contains(@text, 'Please')]"


class Base:

    # 初始化方法
    def __init__(self, driver):
        log.info("正在初始化，driver对象：{}".format(driver))
        self.driver = driver

    # 查找元素方法
    def base_find(self, loc, timeout=10, poll=0.5):
        log.info("正在查找元素：{}".format(loc))
        return WebDriverWait(self.driver, timeout, poll).until(EC.presence_of_element_located(loc))

    # 点击方法
    def base_click(self, loc):
        log.info("正调用点击元素：{}".format(loc))
        self.base_find(loc).click()

    # 输入方法
    def base_input(self, loc, value):
        log.info("正调用输入元素方法：{} 输入内容：{}".format(loc,value))
        # 获取元素
        el = self.base_find(loc)
        # 清空
        el.clear()
        # 输入
        el.send_keys(value)

    # 获取文本方法
    def base_get_text(self, loc):
        log.info("正调用获取元素信息方法：{}".format(loc))
        return self.base_find(loc).text

    # 截图方法
    def base_get_img(self):
        log.info("正调用截图方法")
        img_path = DIR_PATH + os.sep + "report" + os.sep + "img" + os.sep + "{}.png".format(time.strftime("%Y%m%d%H%M%S"))
        self.driver.get_screenshot_as_file(img_path)

    # 切换frame
    def base_switch_frame(self, loc):
        log.info("正在调用切换frame方法，切换对象：{}".format(loc))
        # 获取元素
        el = self.base_find(loc)
        # 执行切换
        self.driver.switch_to.frame(el)

    # 恢复frame
    def base_default_frame(self):
        self.driver.switch_to.default_content()

    # 判断元素是否存在
    def base_element_exist(self, loc):
        try:
            self.base_find(loc, timeout=2)
            log.info("判断元素存在：{}".format(loc))
            return True
        except:
            log.info("判断元素不存在：{}".format(loc))
            return False

    # 获取元素属性方法
    def base_get_attri(self, loc, name):
        log.info("正在获取元素属性方法：{} 属性名：{}".format(loc, name))
        return self.base_find(loc).get_attribute(name)

    # 判断元素是否可见
    def base_is_displayed(self, loc):
        log.info("正在判断元素是否可见：{}".format(loc))
        try:
            el = self.base_find(loc, timeout=2)
            return el.is_displayed()
        except:
            return False

    # 检查表单错误提示是否包含指定文本
    def base_is_error_message_exist(self, message, timeout=5):
        """
        检查表单内的错误提示是否包含指定文本
        :param message: 预期包含的错误文本
        :param timeout: 超时时间
        :return: True/False
        """
        log.info("正在查找表单错误提示，预期文本：{}".format(message))
        try:
            # 尝试多种定位方式
            locators = [
                (By.XPATH, "//*[contains(@text,'{}')]".format(message)),
                (By.XPATH, "//*[contains(@content-desc,'{}')]".format(message)),
            ]
            for loc in locators:
                try:
                    self.base_find(loc, timeout=timeout/len(locators), poll=0.1)
                    log.info("==> 找到错误提示: {}".format(message))
                    return True
                except:
                    continue
            log.info("未找到错误提示")
            return False
        except:
            return False

    # 查找Toast是否存在
    def base_is_toast_exist(self, message, timeout=5):
        """
        根据精确文本查找Toast是否存在
        :param message: 预期的Toast文本（精确匹配）
        :param timeout: 超时时间，默认5秒
        :return: True/False
        """
        # 使用精确的 Toast XPath
        loc = By.XPATH, "//android.widget.Toast[@text='{}']".format(message)
        log.info("正在查找Toast，XPath：{}".format(loc))
        try:
            # Toast 显示时间短，缩短轮询间隔
            self.base_find(loc, timeout=timeout, poll=0.1)
            log.info("==> 成功找到Toast: {}".format(message))
            return True
        except:
            log.info("Toast未找到")
            return False

    # 获取Toast文本
    def base_get_toast_text(self, message):
        loc = By.XPATH, "//*[contains(@text,'{}')]".format(message)
        try:
            el = self.base_find(loc, timeout=5, poll=0.1)
            return el.text
        except:
            return None

    # 滑动屏幕
    def base_swipe(self, tag):
        """
        :param tag: 1:上滑 2:下滑 3:左滑 4:右滑
        """
        time.sleep(1) # 防止页面未渲染完成
        size = self.driver.get_window_size()
        width = size.get("width")
        height = size.get("height")

        if tag == 1:
            log.info("正在向上滑动")
            self.driver.swipe(width * 0.5, height * 0.8, width * 0.5, height * 0.3, 1000)
        if tag == 2:
            log.info("正在向下滑动")
            self.driver.swipe(width * 0.5, height * 0.3, width * 0.5, height * 0.8, 1000)
        if tag == 3:
            log.info("正在向左滑动")
            self.driver.swipe(width * 0.8, height * 0.5, width * 0.2, height * 0.5, 1000)
        if tag == 4:
            log.info("正在向右滑动")
            self.driver.swipe(width * 0.2, height * 0.5, width * 0.8, height * 0.5, 1000)

    # 通过 Android UIAutomator 定位 (高级定位)
    def base_find_by_android_uiautomator(self, loc):
        """
        通过 Android 原生 UIAutomator 语句查找元素
        :param loc: string, e.g., 'new UiSelector().text("Hello")'
        """
        log.info("正在使用 UIAutomator 查找元素：{}".format(loc))
        return self.driver.find_element_by_android_uiautomator(loc)

    # 组合：通过文本定位
    def base_find_by_text(self, text):
        return self.base_find_by_android_uiautomator('new UiSelector().text("{}")'.format(text))

    # 组合：通过包含文本定位
    def base_find_by_text_contains(self, text):
        return self.base_find_by_android_uiautomator('new UiSelector().textContains("{}")'.format(text))

    # --- Logcat 日志辅助方法 (解决Toast一闪而过无法定位的问题) ---
    def base_clear_logcat(self):
        """清空(读取并丢弃)当前的Logcat日志，确保后续读取的是最新的"""
        try:
            self.driver.get_log('logcat')
        except Exception as e:
            log.warning("清理Logcat失败 (可能不支持): {}".format(e))

    def base_is_text_in_logcat(self, text):
        """
        在Logcat日志中查找是否包含指定文本
        :param text: 待查找的文本
        :return: True/False
        """
        log.info("正在Logcat日志中查找文本: {}".format(text))
        try:
            # 获取自上次读取以来的所有日志
            logs = self.driver.get_log('logcat')
            for entry in logs:
                # 检查 message 字段
                if text in entry.get('message', ''):
                    log.info("==> 在Logcat中成功捕获到文本: {}".format(text))
                    return True
            log.info("Logcat中未找到该文本")
            return False
        except Exception as e:
            log.error("读取Logcat失败: {}".format(e))
            return False
