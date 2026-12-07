import sys
import tkinter as tk


def install_dpi_scaling_without_opacity_fade(scaling_tracker):
    if not sys.platform.startswith("win"):
        return

    original_check = scaling_tracker.check_dpi_scaling
    original_function = getattr(original_check, "__func__", original_check)
    if getattr(original_function, "_optiflow_no_opacity_fade", False):
        return

    def check_dpi_scaling_without_opacity_fade(cls):
        scaling_detected = False
        try:
            for window in tuple(cls.window_widgets_dict):
                try:
                    if not window.winfo_exists() or window.state() == "iconic":
                        continue
                    current_dpi_scaling = cls.get_window_dpi_scaling(window)
                except tk.TclError:
                    continue

                if current_dpi_scaling != cls.window_dpi_scaling_dict[window]:
                    cls.window_dpi_scaling_dict[window] = current_dpi_scaling
                    window.block_update_dimensions_event()
                    try:
                        cls.update_scaling_callbacks_for_window(window)
                    finally:
                        window.unblock_update_dimensions_event()
                    scaling_detected = True
        finally:
            delay = (
                cls.loop_pause_after_new_scaling
                if scaling_detected
                else cls.update_loop_interval
            )
            for app in tuple(cls.window_widgets_dict):
                try:
                    app.after(delay, cls.check_dpi_scaling)
                    break
                except tk.TclError:
                    continue
            else:
                cls.update_loop_running = False

    check_dpi_scaling_without_opacity_fade._optiflow_no_opacity_fade = True
    scaling_tracker.check_dpi_scaling = classmethod(
        check_dpi_scaling_without_opacity_fade
    )
