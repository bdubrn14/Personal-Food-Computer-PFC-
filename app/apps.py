import os
from django.apps import AppConfig


class CoreConfig(AppConfig):
    name = "app"
    default_auto_field = "django.db.models.AutoField"
    coordinator = None

    def ready(self):
        # Explicit launch only: migrations, tests, and bare runserver never start hardware.
        if os.environ.get("PFC_START_COORDINATOR") != "true":
            return
        if os.environ.get("SIMULATE") != "true" or os.environ.get("NO_DEVICE") == "true":
            raise RuntimeError("Modernization branch may only start simulated peripherals.")
        from device.coordinator.manager import CoordinatorManager

        self.coordinator = CoordinatorManager()
        self.coordinator.spawn()
