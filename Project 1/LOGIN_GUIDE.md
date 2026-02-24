# ClaimWatch AI - Login System Guide

## 🔐 Login Feature Added!

The application now has a secure login system to protect access to the fraud detection platform.

---

## Demo Credentials

Use any of these accounts to login:

### Admin Account
- **Username:** `admin`
- **Password:** `admin123`

### Demo Account
- **Username:** `demo`
- **Password:** `demo123`

### User Account
- **Username:** `user`
- **Password:** `user123`

---

## How It Works

### 1. First Visit
When you go to `http://localhost:5000`, you'll be redirected to the login page.

### 2. Login Page
- Beautiful gradient design
- Shows ClaimWatch AI features
- Demo credentials displayed
- Remember me option

### 3. After Login
- Access to Dashboard, Predict, and Analytics pages
- Username displayed in navigation bar
- Logout button available

### 4. Session Management
- Your session is maintained across pages
- Logout clears your session
- Automatic redirect if not logged in

---

## Features

✅ **Secure Authentication**
- Session-based login
- Protected routes
- Automatic redirects

✅ **User-Friendly Interface**
- Modern gradient design
- Responsive layout
- Clear error messages

✅ **Demo Credentials**
- Multiple test accounts
- Displayed on login page
- Easy to remember

---

## Testing the Login

### Step 1: Start the Application
```bash
python app.py
```

### Step 2: Open Browser
Go to: `http://localhost:5000`

### Step 3: You'll See the Login Page
- Left side: ClaimWatch AI branding and features
- Right side: Login form

### Step 4: Enter Credentials
Use any of the demo accounts:
- Username: `admin`
- Password: `admin123`

### Step 5: Click "Sign In"
You'll be redirected to the dashboard!

---

## Security Notes

### Current Implementation (Demo)
- Passwords stored in plain text (for demo only)
- Simple session management
- Basic authentication

### For Production Use
You should implement:
1. **Password Hashing** (bcrypt, argon2)
2. **Database Storage** (PostgreSQL, MySQL)
3. **JWT Tokens** (for API authentication)
4. **Rate Limiting** (prevent brute force)
5. **HTTPS** (secure connections)
6. **Password Reset** (email verification)
7. **Two-Factor Authentication** (2FA)

---

## Customization

### Add New Users

Edit `app.py` and add to the USERS dictionary:

```python
USERS = {
    'admin': 'admin123',
    'demo': 'demo123',
    'user': 'user123',
    'newuser': 'newpassword'  # Add here
}
```

### Change Session Timeout

Edit `config.py`:

```python
from datetime import timedelta

class Config:
    PERMANENT_SESSION_LIFETIME = timedelta(hours=1)
```

### Customize Login Page

Edit `templates/login.html` to change:
- Colors
- Logo
- Features list
- Demo credentials display

---

## API Endpoints

### Login
```bash
POST /api/login
Content-Type: application/json

{
  "username": "admin",
  "password": "admin123"
}

Response:
{
  "success": true,
  "message": "Login successful"
}
```

### Logout
```bash
GET /logout

Redirects to login page
```

---

## Protected Routes

These routes require login:
- `/` - Dashboard
- `/predict` - Prediction page
- `/analytics` - Analytics page

These routes are public:
- `/login` - Login page
- `/api/login` - Login API

---

## Troubleshooting

### "Session expired" or redirected to login
- Your session timed out
- Login again with demo credentials

### Can't login with correct credentials
- Check if username/password are correct
- Check browser console for errors
- Restart the application

### Logout doesn't work
- Clear browser cookies
- Restart the application
- Check browser console

---

## Features Overview

### Login Page
- ✅ Gradient background
- ✅ Two-column layout
- ✅ Feature highlights
- ✅ Demo credentials display
- ✅ Remember me option
- ✅ Forgot password link (placeholder)
- ✅ Error/success messages
- ✅ Responsive design

### Navigation Bar
- ✅ Username display
- ✅ Logout button
- ✅ Active page highlighting

### Security
- ✅ Session management
- ✅ Protected routes
- ✅ Automatic redirects
- ✅ Login required decorator

---

## Next Steps

### For Development
1. Test all demo accounts
2. Try logout functionality
3. Test protected routes
4. Check session persistence

### For Production
1. Implement password hashing
2. Add user database
3. Add password reset
4. Implement 2FA
5. Add rate limiting
6. Enable HTTPS
7. Add audit logging

---

## Quick Test

```bash
# 1. Start app
python app.py

# 2. Open browser
http://localhost:5000

# 3. You'll see login page

# 4. Login with:
Username: admin
Password: admin123

# 5. You'll see dashboard with your username

# 6. Click Logout to test logout
```

---

## Screenshots Description

### Login Page
- Left: Purple gradient with ClaimWatch AI branding
- Right: White login form with demo credentials
- Bottom: Demo credentials box

### Dashboard (After Login)
- Top: Navigation with username and logout
- Main: Dashboard with statistics and charts

---

## Success!

You now have a complete login system! 🎉

**Default credentials:**
- Username: `admin`
- Password: `admin123`

**Try it now:** `http://localhost:5000`
