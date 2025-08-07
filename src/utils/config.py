import yaml

def get_config():
    import os
    current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # Go up to src directory
    config_path = os.path.join(current_dir, 'config.yml')
    with open(config_path, encoding='utf-8') as cfgFile:
        config_app = yaml.safe_load(cfgFile)
        cfgFile.close()
        return config_app

    return config_app
 
print(get_config())

