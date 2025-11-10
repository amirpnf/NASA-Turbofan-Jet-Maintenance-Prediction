import os
import json

with open("kaggle.json") as f:
    kaggle_creds = json.load(f)

print(kaggle_creds)

os.environ["KAGGLE_USERNAME"] = kaggle_creds.get("username", None)
os.environ["KAGGLE_KEY"] = kaggle_creds.get("key", None)

from kaggle.api.kaggle_api_extended import KaggleApi
api = KaggleApi()
api.authenticate()

api.dataset_download_files("behrad3d/nasa-cmaps", path="./data", unzip=True)