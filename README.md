# Flask Authentication API

A simple Flask authentication API with user management using MySQL database and session-based authentication. Recent updates include password hashing, improved responses, and the database change made from SQLite to MySQL.

## Features

- User registration and authentication.
- Session-based login/logout (Flask-Login).
- CRUD operations for user management.
- List all users and get current authenticated user.
- Passwords stored hashed using the bcrypt lib.
- MySQL database integration.

## Technologies Used

- Flask - Web framework
- Flask-SQLAlchemy - ORM for database operations
- Flask-Login - Session management and authentication
- MySQL - Database
- bcrypt - Password hashing

>**Note:** All versions used can be seen in the requirements.txt file.

## Installation

1. Clone this repository:
```bash
git clone https://github.com/mmaisonette/sample-flask-auth.git
cd sample-flask-auth
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip3 install -r requirements.txt
```

4. Run the application:
```bash
python3 app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication

#### Login
- POST `/login`
- Description: Authenticate a user and establish a session.
- Request Body:
```json
{
  "username": "<username>",
  "password": "<password>"
}
```
- Success Response: `200 OK`
```json
{
  "message": "Authentication successful!"
}
```
- Error Response: `400 Bad Request`
```json
{
  "message": "Invalid credentials!"
}
```

#### Logout
- GET `/logout`
- Description: Log out the currently authenticated user
- Authentication: Required (login_required)
- Success Response: `200 OK`
```json
{
  "message": "Successful logout!"
}
```

### User Management

#### Create User
- POST `/user`
- Description: Register a new user
- Request Body:
```json
{
  "username": "<username>",
  "password": "<password>"
}
```
- Success Response: `200 OK`
```json
{
  "message": "User registered successfully!"
}
```
- Error Response: `401 Unauthorized`
```json
{
  "message": "Invalid data or username already exists!"
}
```

#### Get User
- GET `/user/<int:id_user>`
- Description: Retrieve user information by ID
- Authentication: Required (login_required)

- Success Response: `200 OK`
```json
{
  "username": "<username>"
}
```
- Error Response: `404 Not Found`
```json
{
  "message": "User not found!"
}
```

#### Update User Password
- PUT `/user/<int:id_user>`
- Description: Update user's password
- Authentication: Required (login_required)
- Request Body:
```json
{
  "password": "<new_password>"
}
```
- Success Response: `200 OK`
```json
{
  "message": "User {id_user} updated successfully!"
}
```
- Error responses:
  - `404 Not Found`:
  ```json
  {
    "message": "User not found!"
  }
  ```
  - `403 Forbidden`:
  ```json
  {
    "message": "Operation not allowed!"
  }
  ```

#### Delete User
- DELETE `/user/<int:id_user>`
- Description: Delete a user account
- Authentication: Required (login_required)
- Restrictions: Cannot delete currently authenticated user
- Success Response: `200 OK`
```json
{
  "message": "User {id_user} deleted successfully!"
}
```
- Error Responses:
  - `403 Forbidden` (attempting to delete using a different role than admin):
  ```json
  {
    "message": "Operation not allowed!"
  }
  ```
  - `403 Forbidden` (attempting to delete current user):
  ```json
  {
    "message": "User deletion not allowed!"
  }
  ```
  - `404 Not Found`:
  ```json
  {
    "message": "User not found!"
  }
  ```

## Database Schema

### User Model
```python
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    password = db.Column(db.String(128), nullable=False)
    role = db.Column(db.String(80), nullable=False, default='user')
```

## Usage Examples

1. Register a new user
```bash
curl -X POST http://localhost:5000/user \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "password": "secure_password"}'
```

2. Login (store cookies)
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "password": "secure_password"}' \
  -c cookies.txt
```

3. Get user by id (authenticated)
```bash
curl -X GET http://localhost:5000/user/1 \
  -b cookies.txt
```

4. Update user password (authenticated)
```bash
curl -X PUT http://localhost:5000/user/1 \
  -H "Content-Type: application/json" \
  -d '{"password": "new_secure_password"}' \
  -b cookies.txt
```

5. List users (authenticated)
```bash
curl -X GET http://localhost:5000/users \
  -b cookies.txt
```

6. Logout (authenticated)
```bash
curl -X GET http://localhost:5000/logout \
  -b cookies.txt
```

7. Delete user (authenticated)
```bash
curl -X DELETE http://localhost:5000/user/1 \
  -b cookies.txt
```

## Security Notes

⚠️ Important: This is a demonstration project and should not be used in production without further hardening:

- Passwords are now stored hashed using the bcrypt lib.
- Input validation and sanitization should be added.

## Development Notes

- The app supports environment-based configuration (SECRET_KEY, DATABASE_URL).
- Session management is handled by Flask-Login.
- All authenticated routes require a valid session.

## License

This project is for educational purposes only.
