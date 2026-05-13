from base import log
from env_config import env_config
from api.reward_api import RewardApi
import importlib


class RewardService:
    """业务编排层：点击领取前先发奖励"""

    def __init__(self, driver):
        # 根据当前包动态导入页面对象
        page_module = importlib.import_module(f"page.{env_config.app_package}.page_app_feedback")
        PageAppFeedback = page_module.PageAppFeedback
        self.page = PageAppFeedback(driver)
        self.reward_api = RewardApi(
            base_url=env_config.get("api_base_url"),
            endpoint=env_config.get("reward_endpoint"),
            token=env_config.get("api_token"),
            token_type=env_config.get("token_type", "Bearer"),
            headers=env_config.get("api_headers")
        )

    def grant_reward_then_click_claim(self, user_id, app_id, coin_amount):
        """
        核心业务流程：先调用接口发奖励，再UI点击领取
        :param user_id: 用户ID
        :param app_id: 应用ID
        :param coin_amount: 金币数量
        :return: 流程执行结果
        """
        # 1. 调用单一奖励接口（先发奖励）
        log.info(f"开始发奖励: user_id={user_id}, app_id={app_id}, coin_amount={coin_amount}")
        api_result = self.reward_api.grant_reward(
            user_id=user_id,
            app_id=app_id,
            coin_amount=coin_amount,
        )

        # 2. UI 侧执行点击领取（复用你现有页面动作）
        log.info("开始UI点击领取操作")
        self.page.page_click_profile_tab()
        self.page.page_click_contact_us()
        self.page.page_click_send_btn()

        # 3. 返回流程信息给用例层断言
        result = {
            "api_result": api_result,
            "ui_clicked": True,
            "user_id": user_id,
            "app_id": app_id,
            "coin_amount": coin_amount,
        }
        log.info(f"混合流程完成: {result}")
        return result
