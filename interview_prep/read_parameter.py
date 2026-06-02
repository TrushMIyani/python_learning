import yaml


def load_parameter(config_path="parameter_config.yaml"):
    with open(config_path, "r") as file:
        config = yaml.safe_load(file)
        return config
