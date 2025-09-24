# extensions.py
from flask_cors import CORS
from pymongo import MongoClient
from .config import Config

cors = CORS()

# Initialize MongoDB client (direct pymongo usage)
client = MongoClient(Config.MONGO_URI)
db = client["jwells-admin"]   # choose your db name
