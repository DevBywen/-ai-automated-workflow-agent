from base import log
from env_config import env_config
from util import GetDriver, read_json
from service.reward_service import RewardService


class TestRewardFlow:
    """奖励流程测试"""

    def setup_class(self):
        # 指定包名
        self.driver = GetDriver.get_app_driver()
        self.service = RewardService(self.driver)

    def teardown_class(self):
        pass

    def test_grant_reward_then_claim(self):
        """测试：先调用接口发奖励，再UI点击领取"""
        # 读取测试数据
        data_path = env_config.get_data_path("reward_flow.json")
        user_id, app_id, coin_amount = read_json(data_path, "reward_flow")[0]

        # 执行业务流程
        result = self.service.grant_reward_then_click_claim(
            user_id=user_id,
            app_id=app_id,
            coin_amount=coin_amount,
        )

        # 断言
        assert result["ui_clicked"] is True, "UI点击领取失败"
        assert result["api_result"].get("success") is True, \
            f"接口调用失败: {result['api_result']}"
