import os
import yaml
from config import DIR_PATH


class EnvConfig:
    """环境配置加载器"""

    def __init__(self, env_name=None):
        """
        初始化配置加载器
        :param env_name: 环境名（dev/test/prod）
        """
        self.env_name = env_name or os.getenv("TEST_ENV", "dev")

        # 加载配置
        self.env_config = self._load_env_config()
        self.app_config = self._load_app_config()

    def _load_env_config(self):
        """加载环境配置"""
        file_path = os.path.join(
            DIR_PATH, "config", f"{self.env_name}.yaml"
        )
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"配置文件不存在: {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def _load_app_config(self):
        """加载应用配置"""
        file_path = os.path.join(
            DIR_PATH, "config", "app.yaml"
        )
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"应用配置文件不存在: {file_path}")

        with open(file_path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f) or {}

    def get(self, key, default=None):
        """获取环境配置"""
        return self.env_config.get(key, default)

    def get_app(self, key, default=None):
        """获取应用配置"""
        return self.app_config.get(key, default)

    def get_data_path(self, filename):
        """获取数据文件路径"""
        return os.path.join(DIR_PATH, "data", filename)

# 全局配置实例
env_config = EnvConfig()
