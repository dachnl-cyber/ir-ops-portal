from flask import Flask
import config
from .routes import bp

def create_app():
    app = Flask(__name__, template_folder="../templates")
    app.config["SECRET_KEY"] = config.SECRET_KEY
    app.register_blueprint(bp)
    return app
