# 🔐 User Registration & Authentication Guide

## Overview
ClaimWatch AI now includes a complete user registration and authentication system with secure password storage using SHA-256 hashing with salt.

## Features

### 1. User Registration
- Create new user accounts with username, email, and password
- Password strength validation (minimum 8 characters, uppercase, lowercase, number)
- Email validation
- Duplicate username/email detection
- Secure password hashing with random salt

### 2. User Authentication
- Login with username and password
- Session-based authentication
- Password verification against hashed values
- Last login tracking

### 3. Database Storage
- SQLite database stores all user information
- Users table with fields:
  - id (auto-increment primary key)
  - username (unique)
  - email (unique)
  - password_hash (SHA-256)
  - salt (random 64-character hex)
  - full_name
  - role (user/admin)
  - is_active (account status)
  - created_at (timestamp)
  - last_login (timestamp)

## How to Use

### Register a New Account

1. Start the application:
   ```bash
   python app.py
   ```

2. Open your browser and go to:
   ```
   http://localhost:5000/login
   ```

3. Click "Create Account" link at the bottom

4. Fill in the registration form:
   - Full Name: Your full name
   - Username: Choose a unique username (min 3 characters)
   - Email: Your email address
   - Password: Create a strong password (min 8 chars, uppercase, lowercase, number)
   - Confirm Password: Re-enter your password

5. Click "Create Account"

6. You'll be redirected to login page after successful registration

### Login

1. Go to http://localhost:5000/login

2. Enter your username and password

3. Click "Sign In"

4. You'll be redirected to the dashboard

### Default Admin Account

A default admin account is automatically created:
- Username: `admin`
- Password: `admin123`
- Role: admin

**Important:** Change the admin password after first login in production!

## Password Requirements

For security, passwords must meet these requirements:
- Minimum 8 characters
- At least one uppercase letter (A-Z)
- At least one lowercase letter (a-z)
- At least one number (0-9)

Examples of valid passwords:
- `Password123`
- `SecurePass1`
- `MyPass2024`

## Security Features

### Password Hashing
- Passwords are never stored in plain text
- SHA-256 hashing algorithm
- Unique random salt for each user (64 characters)
- Salt is stored separately and combined with password before hashing

### Session Management
- Session-based authentication using Flask sessions
- Sessions expire when browser is closed
- Logout clears all session data

### Input Validation
- Username length validation (min 3 characters)
- Email format validation
- Password strength validation
- Duplicate username/email prevention
- SQL injection protection through parameterized queries

## API Endpoints

### POST /api/register
Register a new user account.

**Request Body:**
```json
{
  "username": "johndoe",
  "email": "john@example.com",
  "password": "SecurePass123",
  "confirm_password": "SecurePass123",
  "full_name": "John Doe"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Registration successful! Please login."
}
```

**Response (Error):**
```json
{
  "success": false,
  "message": "Username or email already exists"
}
```

### POST /api/login
Authenticate user login.

**Request Body:**
```json
{
  "username": "johndoe",
  "password": "SecurePass123"
}
```

**Response (Success):**
```json
{
  "success": true,
  "message": "Login successful"
}
```

**Response (Error):**
```json
{
  "success": false,
  "message": "Invalid username or password"
}
```

## Database Location

User data is stored in:
```
data/claims.db
```

The database is automatically created when you first run the application.

## Troubleshooting

### "Username or email already exists"
- Try a different username or email
- Check if you already registered with this information

### "Password must contain uppercase, lowercase, and number"
- Make sure your password has at least one capital letter, one lowercase letter, and one number
- Example: `MyPassword123`

### "Passwords do not match"
- Make sure both password fields have the exact same value
- Check for extra spaces or typos

### Can't login after registration
- Make sure you're using the correct username (not email)
- Password is case-sensitive
- Try resetting your browser cache (Ctrl+Shift+R)

## File Structure

```
src/utils/auth.py          # Authentication module
app.py                     # Main application with auth routes
templates/login.html       # Login page with animations
templates/register.html    # Registration page with animations
data/claims.db            # SQLite database (auto-created)
```

## Next Steps

After setting up authentication, you can:
1. Create multiple user accounts for your team
2. Implement role-based access control (admin vs user)
3. Add password reset functionality
4. Add email verification
5. Implement two-factor authentication (2FA)
6. Add user profile management

## Production Deployment

For production use:
1. Change the default admin password
2. Use HTTPS for secure communication
3. Set a strong SECRET_KEY in config.py
4. Consider using PostgreSQL instead of SQLite
5. Implement rate limiting for login attempts
6. Add CAPTCHA to prevent automated attacks
7. Enable audit logging for security events

---

**Need Help?** Check TROUBLESHOOTING.md or contact support.
