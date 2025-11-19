from django.apps import AppConfig

class IncidentsConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "incidents"

    def ready(self):
        # import signals if you use them (we used perform_create), this is optional
        import incidents.signals  # noqa
