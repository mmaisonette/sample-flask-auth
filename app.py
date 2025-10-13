"""
Flask application module providing simple user authentication and user CRUD endpoints.

This module configures a Flask application with Flask-Login and SQLAlchemy to demonstrate
basic session-based authentication and user management. It is intended as a minimal,
instructional example and is not secure for production use.

Configuration:
- SECRET_KEY: used by Flask to sign session cookies.
- SQLALCHEMY_DATABASE_URI: database connection string (MySQL used in this example).
- Flask-Login is initialized and login_view is set to 'login' to redirect unauthenticated
    requests when using login_required.

Security note:
- Passwords in this example are stored 'hashed based' using bcrypt.

Routes and behavior:
- POST /login
    - Purpose: Authenticate a user and establish a session.
    - Expected JSON payload: { "username": "<str>", "password": "<str>" }
    - Success: logs in the user via flask_login.login_user and returns JSON message with 200.
    - Failure: invalid credentials or missing fields return JSON error with 400.
    - Notes: Uses User.query.filter_by(username=...).first() and compares password directly.

- GET /logout
    - Purpose: Log out the currently authenticated user.
    - Authentication: Protected by @login_required; user must be logged in.
    - Behavior: Calls flask_login.logout_user() and returns a success JSON message.

- POST /user
    - Purpose: Create a new user record.
    - Expected JSON payload: { "username": "<str>", "password": "<str>" }
    - Success: Adds the new user to the DB session, commits, and returns a success message.
    - Failure: Missing fields return a JSON error with 401 (as implemented).

- GET /user/<int:id_user>
    - Purpose: Retrieve a user's public data (username) by id.
    - Authentication: Protected by @login_required.
    - Success: Returns {"username": <username>} with 200.
    - Failure: If user not found, returns 404 and error JSON.

- PUT /user/<int:id_user>
    - Purpose: Update an existing user's password.
    - Authentication: Protected by @login_required.
    - Expected JSON payload: { "password": "<str>" }
    - Success: Updates the password, commits the change, and returns a success message.
    - Failure: Missing user or missing password -> 404 with error JSON.

- DELETE /user/<int:id_user>
    - Purpose: Delete a user account by id.
    - Authentication: Protected by @login_required.
    - Special rule: Deletion of the currently authenticated user is prevented and returns 403.
    - Success: Deletes the user record, commits, and returns a success message.
    - Failure: If user not found, returns 404 and error JSON.

Helper function:
- load_user(user_id)
    - Purpose: Flask-Login user loader callback used to restore a user from session.
    - Behavior: Returns the User model instance for the given user_id or None if not found.
    - Notes: Expects User.query.get(user_id). The returned object should implement the methods
        required by Flask-Login (is_authenticated, is_active, is_anonymous, get_id).

Usage notes:
- This module demonstrates core concepts: route handlers, request.json payload handling,
    flask-login decorators and helpers, and SQLAlchemy session usage (db.session.add/commit).
- For production, add input validation, error handling, CSRF protection (if applicable),
    secure password handling, HTTPS, rate limiting, and proper configuration management.

Last updated: 2025-10-13
- Clarified security note and added "Last updated" metadata.
- No behavioral changes made; documentation only.
"""
from flask import Flask, request, jsonify
from flask_login import LoginManager, login_user, current_user, logout_user, login_required
import bcrypt
from models.user import User
from database import db

app = Flask(__name__)
app.config['SECRET_KEY'] = "your_secret_key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:admin123@127.0.0.1:3306/flask-crud'

login_manager = LoginManager()
db.init_app(app)
login_manager.init_app(app)

# view login
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    """Load and return a User by its identifier.

    Parameters
    ----------
    user_id : int or str
        The primary key of the user to load.

    Returns
    -------
    User or None
        The User instance if found, otherwise None.

    Notes
    -----
    Intended for use as a Flask-Login user_loader callback.

    Last updated: 2025-10-13
    - Added metadata about last update. No behavioral changes.
    """
    return User.query.get(user_id)

@app.route('/login', methods=["POST"])
def login():
    """
    Authenticate a user from JSON payload and log them in.

    Reads 'username' and 'password' from request.json, verifies the credentials
    against the User model, calls login_user on success, and returns a JSON
    response indicating success or failure.

    Returns:
        Flask Response: JSON message with success on valid credentials or an
        error message and 400 status code for invalid credentials.

    Last updated: 2025-10-13
    - Documented that bcrypt.checkpw is used for password comparison.
    - No changes to logic.
    """
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username and password:
        # Login
        user = User.query.filter_by(username=username).first()

        if user and bcrypt.checkpw(str.encode(password), str.encode(user.password)):
            login_user(user)
            print(current_user)
            return jsonify({"message": "Authentication successful!"})

    return jsonify({"message": "Invalid credentials!"}), 400

@app.route('/logout', methods=["GET"])
@login_required
def logout():
    """Log out the current user and return a JSON success message.

    Uses Flask-Login's logout_user() to end the user's session and returns a JSON
    response indicating the logout was successful.

    Last updated: 2025-10-13
    - Added last-update metadata. No functional changes.
    """
    logout_user()
    return jsonify({"message": "Successful logout!"})

@app.route('/user', methods=["POST"])
def create_user():
    """
    Create a new user from the incoming JSON request.

    Expects a JSON payload with "username" and "password" fields available on
    flask.request. If both fields are present, a new User is created, added to the
    database session, and committed. Returns a JSON success message. If the data
    is missing or invalid, returns a JSON error message with a 401 status code.

    Returns:
        flask.Response: JSON response indicating success (default 200) or error (401).

    Last updated: 2025-10-13
    - Documented that bcrypt.hashpw is used to hash passwords before storing.
    - Note: hashing in this example is for illustration; prefer modern hashing libs and storage.
    """
    data = request.json
    username = data.get("username")
    password = data.get("password")

    if username and password:
        hashed_password = bcrypt.hashpw(str.encode(password), bcrypt.gensalt())
        user = User(username=username, password=hashed_password, role='user')
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "User registered successfully!"})
    return jsonify({"message": "Invalid data or username already exists!"}), 401

@app.route('/user/<int:id_user>', methods=["GET"])
@login_required
def read_user(id_user):
    """
    Retrieve a user by ID and return their username.

    Args:
        id_user (int): The ID of the user to look up.

    Returns:
        dict: A dictionary with the user's username if found, e.g. {"username": "john"}.
        tuple: A Flask JSON response and 404 status code if the user is not found.

    Last updated: 2025-10-13
    - Added last-update metadata. No logic changes.
    """
    user = User.query.get(id_user)

    if user:
        return {"username": user.username}

    return jsonify({"message": "User not found!"}), 404

@app.route('/user/<int:id_user>', methods=["PUT"])
@login_required
def update_user(id_user):
    """
    Update a user's password.

    Parameters:
        id_user (int): ID of the user to update.

    Description:
        Reads the request body (request.json) and expects the key "password".
        If the user exists and a password is provided, updates the password in
        the database and commits the session.

    Returns:
        Flask Response: JSON with a success message (HTTP 200) or JSON with
        an error message and 404 status if the user is not found or the password
        is not present in the payload.

    Last updated: 2025-10-13
    - Documented authorization check: users with role "user" may only modify their own record.
    - Note: current implementation stores the new password value directly; consider hashing.
    """
    data = request.json
    user = User.query.get(id_user)
    password = data.get("password")

    if id_user != current_user.id and current_user.role == "user":
        return jsonify({"message": "Operation not allowed!"}), 403

    if user and password:
        hashed_password = bcrypt.hashpw(str.encode(password), bcrypt.gensalt())
        user.password = hashed_password
        db.session.commit()

        return jsonify({"message": f"User {id_user} updated successfully!"})

    return jsonify({"message": "User not found!"}), 404

@app.route('/user/<int:id_user>', methods=["DELETE"])
@login_required
def delete_user(id_user):
    """
    Delete a user by ID.

    Checks that the requested user is not the currently authenticated user, then
    attempts to remove the user from the database.

    Parameters:
        id_user (int): The ID of the user to delete.

    Returns:
        flask.Response: JSON response with a message and appropriate HTTP status:
            - 403 if deletion of the current user is attempted,
            - 200 on successful deletion,
            - 404 if the user does not exist.

    Last updated: 2025-10-13
    - Documented that only users with role "admin" can delete other users.
    - Note: self-deletion is explicitly prevented by this implementation.
    """
    user = User.query.get(id_user)

    if current_user.role != "admin":
        return jsonify({"message": "Operation not allowed!"}), 403

    if id_user == current_user.id:
        return jsonify({"message": "User deletion not allowed!"}), 403

    if user:
        db.session.delete(user)
        db.session.commit()

        return jsonify({"message": f"User {id_user} deleted successfully!"})

    return jsonify({"message": "User not found!"}), 404

if __name__ == '__main__':
    app.run(debug=True)
