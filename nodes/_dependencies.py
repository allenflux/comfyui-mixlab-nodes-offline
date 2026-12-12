from importlib import import_module


def require_module(module_name, package_name, feature):
    try:
        return import_module(module_name)
    except ImportError as exc:
        raise RuntimeError(
            f"{feature} 缺少 Python 依赖 {package_name}。"
            f"请在 ComfyUI 的 Python 环境中安装 {package_name} 离线 wheel 后重试。"
        ) from exc
