
from flask import Flask
from app.models import db


def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "luc-tra-sua-secret-key"

    app.config["SQLALCHEMY_DATABASE_URI"] = (
        "sqlite:///quan_luc_tra_sua.db"
    )

    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)

      from app.routes import main
    app.register_blueprint(main)

    with app.app_context():
        db.create_all()

    return app
