from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_login import LoginManager
from flask_mail import Mail

app = Flask(__name__)

app.config['SECRET_KEY'] = '75317531'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///site.db'
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
app.config['MAIL_SERVER'] = 'smtp.googlemail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'shresthakishor797@gmail.com'
app.config['MAIL_PASSWORD'] = 'SundaY@1'
mail = Mail(app)

#To redirect to login route whenever user try to access route that requires login first
login_manager.login_view = 'login'

#To style the "first login please" message in info style
login_manager.login_message_category = 'info'


# routes file also imports db from this file, so if we import routes at the top before creating db instance, then the routes
# will not find db and we'll get error so import routes after creating db

from flaskblog import routes
