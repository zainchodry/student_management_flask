from flask import Flask
from app.extenshions import db, login_manager, migrate
from app.config import Config
from app.models import User
import os



def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)



    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))


    from app.routes.routes import main

    app.register_blueprint(main)



    with app.app_context():
        db.create_all()


    return app

