from django.apps import AppConfig


class AccountsConfig(AppConfig):
    name = "accounts"

    def ready(self):
        """When apps starting looks for signals"""
        import accounts.signals
