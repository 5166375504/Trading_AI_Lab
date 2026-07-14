from config.settings import APP_NAME, VERSION, DEBUG


class ConfigManager:
    def __init__(self):
        self.app_name = APP_NAME
        self.version = VERSION
        self.debug = DEBUG

    def show_config(self):
        print(f"Aplicación: {self.app_name}")
        print(f"Versión: {self.version}")
        print(f"Debug: {self.debug}")


if __name__ == "__main__":
    config = ConfigManager()
    config.show_config()