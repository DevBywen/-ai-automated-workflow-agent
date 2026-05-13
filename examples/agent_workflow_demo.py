import asyncio
import sys
import os

# mock project root for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
try:
    from service.reward_service import RewardService
except ImportError:
    class RewardService: pass

# 这是 AI Workflow Agent 的演示入口
# 展示了如何利用 Planner 规划并通过 Executor 分配给不同的基础服务执行

class AutomateAgentPlanner:
    def __init__(self, objective: str):
         self.objective = objective
         self.task_graph = []

    def plan_workflow(self):
        print(f"[*] Planner 开始解析意图: {self.objective}")
        # 模拟 LLM DAG 生成
        self.task_graph = [
            {"step": 1, "action": "web_search", "args": {"query": "最新市场数据"}},
            {"step": 2, "action": "extract_form", "args": {"context_key": "web_results"}},
            {"step": 3, "action": "claim_reward", "args": {"user_id": "test_001"}}
        ]
        print("[*] DAG 任务图已生成:", [t['action'] for t in self.task_graph])

class ExecutorRouter:
    @staticmethod
    async def run_task(task_node):
        action = task_node["action"]
        print(f"\n[Executor] 分发子任务: {action}")

        if action == "web_search":
             print(" ---> 正在调用 Search Agent...")
             await asyncio.sleep(1)
             return {"status": "success", "data": "市场趋势报告2026.pdf"}

        elif action == "extract_form":
             print(" ---> 正在调用 Vision Agent 解析表单...")
             await asyncio.sleep(1)
             return {"status": "success", "entities": [{"id": 1, "value": "A"}]}

        elif action == "claim_reward":
             print(" ---> 调度底层 Service 触发业务流...")
             # 这里无缝衔接原有的 PO 模型/API 操作
             service = RewardService()
             # mock 成功
             await asyncio.sleep(1)
             print(" ---> 业务流触发成功，回调结果一致性校验。")
             return {"status": "success"}

async def main():
    planner = AutomateAgentPlanner("收集市场最新数据并自动触发奖励分发业务")
    planner.plan_workflow()

    for task in planner.task_graph:
         result = await ExecutorRouter.run_task(task)
         if result.get("status") != "success":
             print(f"[Error] 节点 {task['step']} 阻断，触发 ReAct 修正回退...")
             break

    print("\n[+] 全局工作流闭环完成，结果已持久化至 Vector DB。")

if __name__ == "__main__":
    asyncio.run(main())
