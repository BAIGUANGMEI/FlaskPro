class Config:

    # Base Configuration
    PORT = 5050

    # MySQL
    SECRET_KEY = 'YourSecretKeyHere'
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://YourUsername:YourPassword@127.0.0.1:3306/YourDatabaseName'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False