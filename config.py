import os
import mongomock

class DevConfig():

        MONGODB_SETTINGS = {
            "db": os.getenv("MONGODB_DB"),
            "host": os.getenv("MONGODB_HOST"),
            "port": int(os.getenv("MONGODB_PORT") or 27017),
            "username": os.getenv("MONGODB_USERNAME"),
            "password": os.getenv("MONGODB_PASSWORD")
        }


class ProdConfig():

        # Em produção (ex.: MongoDB Atlas) use uma URI completa em MONGODB_URI,
        # ex.: mongodb+srv://user:senha@cluster.mongodb.net/users
        MONGODB_SETTINGS = {
            "host": os.getenv("MONGODB_URI") or os.getenv("MONGODB_HOST"),
            "db": os.getenv("MONGODB_DB", "users"),
        }


class MockConfig():

        MONGODB_SETTINGS = {
            "db": "users",
            "host": "mongodb://localhost",
            "mongo_client_class": mongomock.MongoClient,
        }