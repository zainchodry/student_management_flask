from flask import Flask
from app.extenshions import db, login_manager, migrate
from app.config import Config
from app.models import User
import os
from flask_login import current_user




def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)



    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    @app.context_processor
    def inject_user():
        return dict(current_user = current_user)

    login_manager.login_view = 'auth.login'


    from app.routes.routes import main
    from app.routes.auth import auth
    app.register_blueprint(main)
    app.register_blueprint(auth)





    with app.app_context():
        db.create_all()


    return app

