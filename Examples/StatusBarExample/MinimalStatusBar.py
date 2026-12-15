import time

import unreal


class MinimalStatusBar:
    # Keep this value the same as "Aka" in MinimalStatusBar.json.
    SERVICE_ID = "MinimalStatusBar"

    def __init__(self):
        self.started_at = 0.0
        self.heartbeat = 0

    def start(self):
        """Called once when the service starts."""
        self.started_at = time.monotonic()
        self.heartbeat = 0
        self._update_tooltip("Running")
        unreal.log("MinimalStatusBar started")

    def tick(self):
        """Called every second while the service is running."""
        self.heartbeat += 1
        self._update_tooltip("Running")

    def stop(self):
        """Called once when the service stops."""
        self._update_tooltip("Stopped")
        self.started_at = 0.0
        unreal.log("MinimalStatusBar stopped")

    def show_info(self):
        """Menu action: query and display the current service state."""
        running = unreal.PythonBPLib.is_status_bar_chameleon_service_running(
            self.SERVICE_ID
        )
        state = "Running" if running else "Stopped"
        unreal.PythonBPLib.notification(self._status_text(state), expire_duration=1)

    def toggle(self):
        """Menu action: start or stop the service."""
        running = unreal.PythonBPLib.is_status_bar_chameleon_service_running(
            self.SERVICE_ID
        )
        unreal.PythonBPLib.set_status_bar_chameleon_service_running(
            self.SERVICE_ID, not running
        )

    def _update_tooltip(self, state):
        unreal.PythonBPLib.set_status_bar_chameleon_tool_tip_text(
            self.SERVICE_ID, self._status_text(state)
        )

    def _status_text(self, state):
        uptime = time.monotonic() - self.started_at if self.started_at else 0.0
        return (
            "Minimal Status Bar\n"
            f"State: {state}\n"
            f"Heartbeat: {self.heartbeat}\n"
            f"Uptime: {uptime:.0f}s"
        )


# This is the current service instance. Use get_service() to access it.
_service = MinimalStatusBar()


def get_service() -> MinimalStatusBar:
    """Return the current service instance."""
    return _service
