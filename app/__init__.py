from flask import Flask

from .api.admin import admin

from .extensions import init_middleware

def create_app():
    app = Flask(__name__)

    app.register_blueprint(blueprint=admin)


    app.config.from_object('config.DevelopmentConfig')


    init_middleware(app)

    return app