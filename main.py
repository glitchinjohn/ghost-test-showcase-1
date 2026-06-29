import json
import argparse

def load_config(path):
    with open(path) as f:
        data = json.load(f)
    return data["settings"]  # This will KeyError on empty config

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config")
    args = parser.parse_args()
    config = load_config(args.config)
    print(config)
