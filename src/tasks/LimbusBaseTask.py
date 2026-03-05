from ok import BaseTask


class LimbusBaseTask(BaseTask):
    """
    边狱公司自动化任务基类。
    所有具体任务类都应继承此类，而不是直接继承 BaseTask。
    在此处添加边狱公司特有的通用工具方法。
    """

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    # ── 通用 UI 操作 ──────────────────────────────────────────────

    def wait_for_main_screen(self, timeout: int = 30) -> bool:
        """
        等待游戏主界面出现（通过 OCR 或模板匹配判断）。
        目前为占位方法，后续采集截图后完善。
        """
        self.log_info('等待主界面...')
        self.sleep(2)
        return True

    def click_confirm(self):
        """点击通用确认/OK 按钮（采集截图后完善）。"""
        self.log_info('点击确认按钮')

    def click_skip(self):
        """跳过对话或过场动画。"""
        self.send_key('space', after_sleep=0.5)

    def enable_auto_battle(self):
        """开启游戏内自动战斗（点击自动战斗按钮）。"""
        self.log_info('开启自动战斗')
        # TODO: 后续根据实际 UI 坐标或模板完善
