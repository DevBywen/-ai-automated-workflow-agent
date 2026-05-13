import pytest
from base import log
from env_config import env_config
from util import GetDriver, read_json
from service.novice_task_service import NoviceTaskService


class TestNoviceTask:
    """新手任务测试"""

    def setup_class(self):
        self.driver = GetDriver.get_app_driver()
        self.service = NoviceTaskService(self.driver)

    def teardown_class(self):
        pass

    def test_novice_task_1(self):
        """测试新手任务1：先调用接口发奖励，再UI点击领取，断言Toast"""
        data_path = env_config.get_data_path("novice_task.json")
        tasks_data = read_json(data_path, "novice_tasks")

        # read_json 跳过 desc，返回 (user_id, app_id, coin_amount, task_number, expect_toast)
        user_id, app_id, coin_amount, task_number, expect_toast = tasks_data[0]

        result = self.service.complete_novice_task(
            user_id=user_id,
            app_id=app_id,
            coin_amount=coin_amount,
            task_number=task_number,
            expect_toast=expect_toast,
        )

        assert result["api_result"].get("success") is True, \
            f"接口调用失败: {result['api_result']}"
        assert result["ui_clicked"] is True, "UI点击领取失败"
        assert result["toast_detected"] is True, \
            f"Toast未出现，预期: {expect_toast}"
        assert result["task_number"] == 1, "任务编号不匹配"

    def test_novice_task_2(self):
        """测试新手任务2：先调用接口发奖励，再UI点击领取，断言Toast"""
        data_path = env_config.get_data_path("novice_task.json")
        tasks_data = read_json(data_path, "novice_tasks")

        user_id, app_id, coin_amount, task_number, expect_toast = tasks_data[1]

        result = self.service.complete_novice_task(
            user_id=user_id,
            app_id=app_id,
            coin_amount=coin_amount,
            task_number=task_number,
            expect_toast=expect_toast,
        )

        assert result["api_result"].get("success") is True, \
            f"接口调用失败: {result['api_result']}"
        assert result["ui_clicked"] is True, "UI点击领取失败"
        assert result["toast_detected"] is True, \
            f"Toast未出现，预期: {expect_toast}"
        assert result["task_number"] == 2, "任务编号不匹配"

        task_1_data = tasks_data[0]
        assert app_id != task_1_data[1], "任务2的app_id不能与任务1相同"
