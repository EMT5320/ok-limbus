import os

version = "dev"
# 不需要修改 version，Github Action 打包时会自动替换

config = {
    'debug': False,        # False = 正式模式，True = 调试模式（会在游戏上绘制检测框）
    'use_gui': True,       # 必须为 True
    'config_folder': 'configs',
    'global_configs': [],  # 全局配置项（暂无）
    'gui_icon': 'icons/icon.png',
    'wait_until_before_delay': 0,
    'wait_until_check_delay': 0,
    'wait_until_settle_time': 0,
    'ocr': {  # 使用 PP-OCRv4 进行文字识别（onnxocr）
        'lib': 'onnxocr',
        'params': {
            'use_openvino': True,
        }
    },
    'windows': {  # 边狱公司 Windows 客户端配置
        'exe': ['LimbusCompany.exe'],  # 边狱公司可执行文件名（Steam 版本）
        # 'hwnd_class': 'UnrealWindow',  # UE 引擎游戏，可解注释以提高窗口匹配准确度
        # interaction 可选值:
        #   Genshin        - 某些操作可后台，部分游戏支持
        #   PostMessage    - 可后台点击，极少游戏支持
        #   ForegroundPostMessage - 前台使用 PostMessage
        #   Pynput/PyDirect - 仅支持前台使用
        'interaction': 'PostMessage',
        'capture_method': ['WGC', 'BitBlt_RenderFull'],
        'check_hdr': True,
        'force_no_hdr': False,
        'require_bg': True
    },
    'start_timeout': 120,  # 等待游戏启动超时时间（秒）
    'window_size': {       # ok-script 工具窗口大小
        'width': 1200,
        'height': 800,
        'min_width': 600,
        'min_height': 450,
    },
    'supported_resolution': {
        'ratio': '16:9',          # 边狱公司支持 16:9 分辨率
        'min_size': (1280, 720),  # 最低支持分辨率 720p
    },
    'links': {
        'default': {
            'github': 'https://github.com/your-username/ok-limbus-company',
        }
    },
    'screenshots_folder': 'screenshots',  # 截图存放目录，每次启动会清空
    'gui_title': '边狱巴士公司助手',         # 工具窗口标题
    'template_matching': {  # OpenCV 模板匹配配置
        'coco_feature_json': os.path.join('assets', 'result.json'),
        'default_horizontal_variance': 0.002,
        'default_vertical_variance': 0.002,
        'default_threshold': 0.8,
    },
    'version': version,
    'onetime_tasks': [   # 用户点击触发的一次性任务列表（后续在此添加）
        ['ok', 'DiagnosisTask'],  # 内置诊断任务，用于验证环境是否正常
    ],
    'trigger_tasks': [],  # 触发式任务列表（后续视需要添加）
}
