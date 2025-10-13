"""
models.user module

Defines the User ORM model used by the Flask application. The User class
inherits from SQLAlchemy's Model and Flask-Login's UserMixin to provide
persistent user records and the attributes/methods required by flask_login.

Model fields
- id (int): Primary key for the user record.
- username (str): Unique username for authentication (stored in a
    String(80) column).
- password (str): Password credential stored in a secure hash.
- role (str): Role assigned to the user (stored in a String(80) column).
    Defaults to 'user'. Use this to gate authorization logic (e.g. 'admin',
    'moderator', 'user').

Integration notes
- This model expects a SQLAlchemy instance named `db` to be available from
    the application's database module (the module imported here as
    `database`).
- To enable session management and login handling, register a user loader
    with flask_login.LoginManager and return instances of this User model.
"""
from flask_login import UserMixin
from database import db

class User(db.Model, UserMixin):
    """User model representing an application user.

    Attributes:
        id (int): Primary key identifier.
        username (str): Unique username for the user.
        password (str): Stored password secured in a hash.
        role (str): Role assigned to the user. Defaults to 'user'. Typical
            values might include 'user', 'admin', 'moderator'.

    Inherits from db.Model for database mapping and UserMixin for Flask-Login support.
    """
    # id (int), username (text), password (text), role (text)
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(80), nullable=False)
    role = db.Column(db.String(80), nullable=False, default='user')
