
# STEP 7: Load Configuration

import json

def load_config():

    with open("config.json", "r") as file:
        config = json.load(file)

    return config
