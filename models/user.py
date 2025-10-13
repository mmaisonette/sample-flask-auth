"""
models.user module

Defines the User ORM model used by the Flask application. The User class
inherits from SQLAlchemy's Model and Flask-Login's UserMixin to provide
persistent user records and the attributes/methods required by flask_login.

Model fields
- id (int): Primary key for the user record.
- username (str): Unique username for authentication (stored in a
    String(80) column).
- password (str): Password credential stored in a String(80) column.

Integration notes
- This model expects a SQLAlchemy instance named `db` to be available from
    the application's database module.
- To enable session management and login handling, register a user loader
    with flask_login.LoginManager and return instances of this User model.

Security note
- The current schema represents a plain-text password column. In production,
    never store passwords in plain text. Use a secure hash (for example,
    werkzeug.security.generate_password_hash and check_password_hash) and
    increase the column length if needed to accommodate the hash output.

Example (conceptual)
        # create a new user (hash the password before storing):
        hashed = generate_password_hash("secret")
        user = User(username="alice", password=hashed)
        db.session.add(user)
        db.session.commit()

        # flask-login user loader:
        @login_manager.user_loader
        def load_user(user_id):
                return User.query.get(int(user_id))

"""
from flask_login import UserMixin
from database import db

class User(db.Model, UserMixin):
    """User model representing an application user.

    Attributes:
        id (int): Primary key identifier.
        username (str): Unique username for the user.
        password (str): Stored password (should be hashed).
        role (str): Role set. The default for almost all is 'user'.

    Inherits from db.Model for database mapping and UserMixin for Flask-Login support.
    """
    # id (int), username (text), password (text), role (text)
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(80), nullable=False, default='user')
