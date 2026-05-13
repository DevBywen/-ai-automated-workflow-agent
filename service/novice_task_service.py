from base import log
from env_config import env_config
from api.reward_api import RewardApi
import importlib


class NoviceTaskService:
    """新手任务业务编排层：先发奖再领取"""

    def __init__(self, driver):
        # 根据当前包动态导入页面对象
        page_module = importlib.import_module(f"page.{env_config.app_package}.page_novice_task")
        PageNoviceTask = page_module.PageNoviceTask
        self.page = PageNoviceTask(driver)

        # 初始化奖励接口
        self.reward_api = RewardApi(
            base_url=env_config.get("api_base_url"),
            endpoint=env_config.get("reward_endpoint"),
            token=env_config.get("api_token"),
            token_type=env_config.get("token_type", "Bearer"),
            headers=env_config.get("api_headers")
        )

    def complete_novice_task(self, user_id, app_id, coin_amount, task_number, expect_toast=None):
        """
        完成新手任务流程：先调用接口发奖励，刷新页面，再UI点击领取，检测Toast
        :param user_id: 用户ID
        :param app_id: 应用ID（每个任务必须不同）
        :param coin_amount: 金币数量
        :param task_number: 任务编号（1 或 2）
        :param expect_toast: 预期的Toast文本，传入则检测
        :return: 流程执行结果
        """
        # 1. 调用三方奖励接口（先发奖励）
        log.info(f"开始发奖励 - 新手任务{task_number}: user_id={user_id}, app_id={app_id}, coin_amount={coin_amount}")
        api_result = self.reward_api.grant_reward(
            user_id=user_id,
            app_id=app_id,
            coin_amount=coin_amount,
        )

        # 2. 刷新页面以更新任务进度（关键步骤）
        log.info(f"刷新页面以更新任务进度 - 新手任务{task_number}")
        self.page.refresh_page()

        # 3. UI 侧点击对应任务的领取按钮
        log.info(f"开始UI点击领取 - 新手任务{task_number}")
        if task_number == 1:
            self.page.click_task_1_claim_button()
        elif task_number == 2:
            self.page.click_task_2_claim_button()
        else:
            raise ValueError(f"无效的任务编号: {task_number}，只支持 1 或 2")

        # 4. 检测领取成功的 Toast（点击后立即检测，Toast 消失很快）
        toast_detected = False
        log.info(f"开始检测Toast - 新手任务{task_number}")
        toast_detected = self.page.is_claim_toast_visible()
        if toast_detected:
            log.info(f"Toast 检测成功 - 新手任务{task_number}")
        else:
            log.warning(f"Toast 未检测到 - 新手任务{task_number}")
            self.page.base_get_img()

        # 5. 返回流程信息给用例层断言
        result = {
            "api_result": api_result,
            "ui_clicked": True,
            "toast_detected": toast_detected,
            "user_id": user_id,
            "app_id": app_id,
            "coin_amount": coin_amount,
            "task_number": task_number,
        }
        log.info(f"新手任务{task_number}流程完成: {result}")
        return result

    def complete_all_novice_tasks(self, tasks_data):
        """
        完成所有新手任务（批量执行）
        :param tasks_data: 任务数据列表 [(user_id, app_id, coin_amount, task_number, expect_toast), ...]
        :return: 所有任务的执行结果列表
        """
        results = []
        for row in tasks_data:
            user_id, app_id, coin_amount, task_number, expect_toast = row
            result = self.complete_novice_task(user_id, app_id, coin_amount, task_number, expect_toast)
            results.append(result)
        return results
