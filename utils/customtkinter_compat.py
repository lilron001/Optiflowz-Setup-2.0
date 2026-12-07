import sys
import tkinter as tk


def install_scaling_opacity_recovery(scaling_tracker):
    if not sys.platform.startswith("win"):
        return

    original_check = scaling_tracker.check_dpi_scaling
    original_function = getattr(original_check, "__func__", original_check)
    if getattr(original_function, "_optiflow_opacity_recovery", False):
        return

    def check_dpi_scaling_with_opacity_recovery(cls):
        try:
            return original_check()
        except Exception:
            # CustomTkinter dims windows during DPI updates; recover if a callback fails.
            for window in tuple(cls.window_widgets_dict):
                try:
                    if window.winfo_exists():
                        window.attributes("-alpha", 1)
                except tk.TclError:
                    continue
            raise

    check_dpi_scaling_with_opacity_recovery._optiflow_opacity_recovery = True
    scaling_tracker.check_dpi_scaling = classmethod(
        check_dpi_scaling_with_opacity_recovery
    )
