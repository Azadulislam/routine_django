from django.apps import AppConfig


class BatchYearConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "batch_year"

    def ready(self):
        import batch_year.signals  # noqa