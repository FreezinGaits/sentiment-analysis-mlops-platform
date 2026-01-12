import os
from datetime import date
from dotenv import load_dotenv
load_dotenv()

DAGSHUB_REPO_OWNER = os.getenv("DAGSHUB_REPO_OWNER")
DAGSHUB_REPO_NAME = os.getenv("DAGSHUB_REPO_NAME")
MLFLOW_TRACKING_URI = os.getenv("MLFLOW_TRACKING_URI")
DATA_PATH = os.getenv("DATA_PATH", "notebooks/data.csv")