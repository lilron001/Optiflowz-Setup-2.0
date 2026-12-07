import os
import sys
import unittest
from unittest.mock import Mock, patch

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

from app import AppManager
from controllers.auth_controller import AuthController
from models.database import DatabaseAuthenticationError, TrafficDB
from utils.customtkinter_compat import install_dpi_scaling_without_opacity_fade


class SignupWiringTests(unittest.TestCase):
    def test_dpi_scaling_never_changes_window_opacity(self):
        class FakeWindow:
            def __init__(self):
                self.dimension_events = []
                self.scheduled_checks = []
                self.opacity_changes = []

            def winfo_exists(self):
                return True

            def state(self):
                return "normal"

            def block_update_dimensions_event(self):
                self.dimension_events.append("blocked")

            def unblock_update_dimensions_event(self):
                self.dimension_events.append("unblocked")

            def attributes(self, *args):
                self.opacity_changes.append(args)

            def after(self, delay, callback):
                self.scheduled_checks.append((delay, callback))

        class FakeScalingTracker:
            window_widgets_dict = {}
            window_dpi_scaling_dict = {}
            update_loop_running = True
            update_loop_interval = 100
            loop_pause_after_new_scaling = 1500
            current_dpi_scaling = 1.5
            callback_error = None

            @classmethod
            def check_dpi_scaling(cls):
                raise AssertionError("The original DPI check must be replaced")

            @classmethod
            def get_window_dpi_scaling(cls, window):
                return cls.current_dpi_scaling

            @classmethod
            def update_scaling_callbacks_for_window(cls, window):
                if cls.callback_error:
                    raise cls.callback_error

        window = FakeWindow()
        FakeScalingTracker.window_widgets_dict = {window: []}
        FakeScalingTracker.window_dpi_scaling_dict = {window: 1.0}
        with patch("utils.customtkinter_compat.sys.platform", "win32"):
            install_dpi_scaling_without_opacity_fade(FakeScalingTracker)
            install_dpi_scaling_without_opacity_fade(FakeScalingTracker)

        FakeScalingTracker.check_dpi_scaling()
        self.assertEqual(window.opacity_changes, [])
        self.assertEqual(window.dimension_events, ["blocked", "unblocked"])
        self.assertEqual(window.scheduled_checks[0][0], 1500)

        FakeScalingTracker.current_dpi_scaling = 2.0
        FakeScalingTracker.callback_error = RuntimeError("DPI callback failed")
        with self.assertRaisesRegex(RuntimeError, "DPI callback failed"):
            FakeScalingTracker.check_dpi_scaling()
        self.assertEqual(window.opacity_changes, [])
        self.assertEqual(
            window.dimension_events,
            ["blocked", "unblocked", "blocked", "unblocked"],
        )
        self.assertEqual(window.scheduled_checks[1][0], 100)

    def test_signup_passes_all_fields_to_auth_and_verification(self):
        manager = AppManager.__new__(AppManager)
        manager.auth = Mock()
        manager.auth.register_user.return_value = True
        manager.show_email_verification_page = Mock()

        manager.handle_signup(
            "First",
            "Last",
            "operator1",
            "operator@example.com",
            "password123",
        )

        manager.auth.register_user.assert_called_once_with(
            "First",
            "Last",
            "operator1",
            "operator@example.com",
            "password123",
            role="operator",
        )
        manager.show_email_verification_page.assert_called_once_with(
            "operator@example.com",
            "operator1",
        )

    def test_disconnected_database_is_not_reported_as_bad_credentials(self):
        database = TrafficDB.__new__(TrafficDB)
        database.supabase = None
        database.logger = Mock()

        with self.assertRaises(DatabaseAuthenticationError):
            database.authenticate_user("operator1", "password-hash")

    def test_login_shows_database_error_when_authentication_is_unavailable(self):
        manager = AuthController.__new__(AuthController)
        manager.db = Mock()
        manager.db.authenticate_user.side_effect = DatabaseAuthenticationError()
        manager.current_user = None

        with patch("controllers.auth_controller.MessageBox.showerror") as show_error:
            self.assertFalse(manager.login("operator1", "password123"))

        show_error.assert_called_once()
        self.assertEqual(show_error.call_args.args[0], "Login unavailable")


if __name__ == "__main__":
    unittest.main()
