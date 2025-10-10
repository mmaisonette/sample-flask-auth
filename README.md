# Flask Authentication API

A simple Flask authentication API with user management functionality using SQLite database and session-based authentication.

## Features

- User registration and authentication
- Session-based login/logout
- CRUD operations for user management
- SQLite database integration
- Flask-Login integration for session management

## Technologies Used

- **Flask 2.3.0** - Web framework
- **Flask-SQLAlchemy 3.1.1** - ORM for database operations
- **Flask-Login 0.6.2** - Session management and authentication
- **SQLite** - Database
- **Werkzeug 2.3.0** - WSGI utilities

## Installation

1. Clone this repository:
```bash
git clone https://github.com/mmaisonette/sample-flask-auth.git
cd sample-flask-auth
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication

#### Login
- **POST** `/login`
- **Description**: Authenticate a user and establish a session
- **Request Body**:
```json
{
  "username": "string",
  "password": "string"
}
```
- **Success Response**: `200 OK`
```json
{
  "message": "Authentication successful!"
}
```
- **Error Response**: `400 Bad Request`
```json
{
  "message": "Invalid credentials!"
}
```

#### Logout
- **GET** `/logout`
- **Description**: Log out the currently authenticated user
- **Authentication**: Required (login_required)
- **Success Response**: `200 OK`
```json
{
  "message": "Successful logout!"
}
```

### User Management

#### Create User
- **POST** `/user`
- **Description**: Register a new user
- **Request Body**:
```json
{
  "username": "string",
  "password": "string"
}
```
- **Success Response**: `200 OK`
```json
{
  "message": "Usuário cadastrado com sucesso!"
}
```
- **Error Response**: `401 Unauthorized`
```json
{
  "message": "Dados inválidos!"
}
```

#### Get User
- **GET** `/user/<int:id_user>`
- **Description**: Retrieve user information by ID
- **Authentication**: Required (login_required)
- **Success Response**: `200 OK`
```json
{
  "username": "string"
}
```
- **Error Response**: `404 Not Found`
```json
{
  "message": "User not found!"
}
```

#### Update User
- **PUT** `/user/<int:id_user>`
- **Description**: Update user's password
- **Authentication**: Required (login_required)
- **Request Body**:
```json
{
  "password": "new_password"
}
```
- **Success Response**: `200 OK`
```json
{
  "message": "User {id} updated successfully!"
}
```
- **Error Response**: `404 Not Found`
```json
{
  "message": "User not found!"
}
```

#### Delete User
- **DELETE** `/user/<int:id_user>`
- **Description**: Delete a user account
- **Authentication**: Required (login_required)
- **Restrictions**: Cannot delete currently authenticated user
- **Success Response**: `200 OK`
```json
{
  "message": "User {id} deleted successfully!"
}
```
- **Error Responses**:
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
    password = db.Column(db.String(80), nullable=False)
```

## Usage Examples

### 1. Register a new user
```bash
curl -X POST http://localhost:5000/user \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "password": "secure_password"}'
```

### 2. Login
```bash
curl -X POST http://localhost:5000/login \
  -H "Content-Type: application/json" \
  -d '{"username": "john_doe", "password": "secure_password"}' \
  -c cookies.txt
```

### 3. Get user information (authenticated)
```bash
curl -X GET http://localhost:5000/user/1 \
  -b cookies.txt
```

### 4. Update user password (authenticated)
```bash
curl -X PUT http://localhost:5000/user/1 \
  -H "Content-Type: application/json" \
  -d '{"password": "new_secure_password"}' \
  -b cookies.txt
```

### 5. Logout (authenticated)
```bash
curl -X GET http://localhost:5000/logout \
  -b cookies.txt
```

### 6. Delete user (authenticated)
```bash
curl -X DELETE http://localhost:5000/user/1 \
  -b cookies.txt
```

## Security Notes

⚠️ **Important**: This is a demonstration project and should not be used in production without proper security enhancements:

- Passwords are stored in **plain text** (should use proper hashing like bcrypt)
- No input validation or sanitization
- No rate limiting
- No CSRF protection
- Uses basic Flask session management
- SQLite database (consider PostgreSQL/MySQL for production)

## Development Notes

- The application runs in debug mode by default
- Database file is created automatically at `instance/database.db`
- Session management is handled by Flask-Login
- All authenticated routes require a valid session

## License

This project is for educational purposes.
