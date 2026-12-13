import yaml


def load_config(path):
    with open(path,'r') as f:
        data = yaml.full_load(f)

    return data