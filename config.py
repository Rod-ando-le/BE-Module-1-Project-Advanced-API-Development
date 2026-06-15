# config.py


class DevelopmentConfig:
    # SQLite: a single local file, no server or credentials needed.
    SQLALCHEMY_DATABASE_URI = "sqlite:///mechanic_shop.db"

    # --- To use MySQL instead, comment the line above and use this:
    # SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://root:YOUR_PASSWORD@localhost/mechanic_shop"

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # Caching (simple in-memory cache, good for development)
    CACHE_TYPE = "SimpleCache"
    CACHE_DEFAULT_TIMEOUT = 60

    DEBUG = True
