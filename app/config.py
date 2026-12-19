import os
from dotenv import load_dotenv
load_dotenv()

API_KEY = os.getenv("INCEPTION_API_KEY")
MODEL_NAME = os.getenv("MODEL_NAME")
BASE_URL = os.getenv("BASE_URL")

