from django.apps import AppConfig

class TestConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'Test.Test'  # This should match your app path in INSTALLED_APPS
