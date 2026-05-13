import os, json, subprocess, re
import appium.webdriver
from appium.options.android import UiAutomator2Options
import logging.handlers
from config import DIR_PATH


def _detect_android_device():
    """自动检测已连接的Android设备信息"""
    result = subprocess.run(['adb', 'devices', '-l'], capture_output=True, text=True, timeout=10)
    lines = [l for l in result.stdout.strip().splitlines()[1:] if l.strip() and 'offline' not in l]
    if not lines:
        raise RuntimeError("未检测到已连接的Android设备，请确认USB连接并开启USB调试")

    parts = lines[0].split()
    udid = parts[0]
    model = ''
    for p in parts:
        if p.startswith('model:'):
            model = p.split(':', 1)[1].replace('_', ' ')
            break

    ver_result = subprocess.run(
        ['adb', '-s', udid, 'shell', 'getprop', 'ro.build.version.release'],
        capture_output=True, text=True, timeout=10
    )
    platform_version = ver_result.stdout.strip() or 'Unknown'

    return udid, model or udid, platform_version


class GetDriver:
    __app_driver = None

    @classmethod
    def get_app_driver(cls, app_package=None):
        """
        获取 Appium Driver（支持多包）
        :param app_package: 应用包名（通用应用），不传则从环境变量读取
        :return: Appium Driver 实例
        """
        if cls.__app_driver is None:
            # 导入配置加载器
            from env_config import EnvConfig

            # 初始化配置
            config = EnvConfig()

            # 自动检测设备
            udid, device_name, platform_version = _detect_android_device()
            print(f"[自动检测] 设备: {device_name} | UDID: {udid} | Android {platform_version}")
            print(f"[当前应用] {config.get_app('app_name')}")

            # 从配置文件加载 capabilities
            capabilities = {
                'platformName': 'Android',
                'appium:automationName': config.get_app('automation_name', 'UiAutomator2'),
                'appium:platformVersion': platform_version,
                'appium:deviceName': device_name,
                'appium:udid': udid,
                'appium:appPackage': config.get_app('app_package'),
                'appium:appActivity': config.get_app('app_activity'),
                'appium:noReset': config.get_app('no_reset', True),
                'appium:autoGrantPermissions': config.get_app('auto_grant_permissions', True),
                'appium:newCommandTimeout': config.get_app('new_command_timeout', 3600)
            }

            options = UiAutomator2Options().load_capabilities(capabilities)
            cls.__app_driver = appium.webdriver.Remote("http://127.0.0.1:4723", options=options)
        return cls.__app_driver


# 读取json工具（支持多包路径）
def read_json(filename, key):
    """
    读取JSON数据文件
    :param filename: 文件名（绝对路径）或相对于 data/ 的文件名（向后兼容）
    :param key: JSON中的key
    :return: 数据列表（去除第一个字段 desc）
    """
    if os.path.isabs(filename):
        file_path = filename
    else:
        file_path = DIR_PATH + os.sep + "data" + os.sep + filename

    arrs = []
    with open(file_path, "r", encoding="utf-8") as f:
        for data in json.load(f).get(key):
            arrs.append(tuple(data.values())[1:])
        return arrs


# 日志封装
class GetLog:
    __log = None
    @classmethod
    def get_log(cls):
        if cls.__log is None:
            # 获取日志器
            cls.__log = logging.getLogger()
            # 设置入口级别
            cls.__log.setLevel(logging.INFO)
            # 获取处理器
            filename = DIR_PATH + os.sep + "report" + os.sep + "log" + os.sep + "tpshop_auto.log"
            tf = logging.handlers.TimedRotatingFileHandler(filename=filename,
                                                           when="midnight",
                                                           interval=1,
                                                           backupCount=3,
                                                           encoding="utf-8")
            # 获取格式器
            fmt = "%(asctime)s %(levelname)s [%(filename)s(%(funcName)s:%(lineno)d)] - %(message)s"
            fm = logging.Formatter(fmt)
            # 将格式器添加到处理器
            tf.setFormatter(fm)
            # 将处理器添加到日志器
            cls.__log.addHandler(tf)
        # 返回日志器
        return cls.__log

if __name__ == '__main__':
    # 预期：[(),()]
    GetLog.get_log().info("日志测试")
    # write_json("202112312300001")
    # print(read_json("expect.json", "expect")[0][0])
