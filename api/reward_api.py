from base.base_api import BaseApi
from base import log


class RewardApi(BaseApi):
    """只保留一个发奖励接口"""

    def __init__(self, base_url, endpoint, token=None, token_type="Bearer", headers=None):
        super().__init__(
            base_url=base_url,
            token=token,
            headers=headers
        )
        self.endpoint = endpoint

        # 如果传入了token_type，更新token格式
        if token and token_type != "Bearer":
            self.set_token(token, token_type)

    def grant_reward(self, user_id, app_id, coin_amount):
        """
        调用真实发奖接口
        :param user_id: 用户ID
        :param app_id: 应用ID
        :param coin_amount: 金币数量（字符串）
        :return: 接口响应数据
        """
        payload = {
            "coinAmount": str(coin_amount),
            "appId": app_id,
            "userId": user_id,
        }
        response = self.post(self.endpoint, json=payload)
        log.info(f"发奖励接口响应: status_code={response.status_code}")

        # 根据你的接口，成功判定是 status_code == 200
        result = {
            "success": response.status_code == 200,
            "status_code": response.status_code,
            "response_body": response.text
        }
        return result
