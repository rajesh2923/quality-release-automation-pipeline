import yaml
from pathlib import Path


class ConfigReader:
    @staticmethod
    def read_yaml(file_path: str) -> dict:
        path = Path(file_path)
        if not path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        with open(path, "r", encoding="utf-8") as file:
            return yaml.safe_load(file)

    @staticmethod
    def get_config() -> dict:
        return ConfigReader.read_yaml("config/config.yaml")
