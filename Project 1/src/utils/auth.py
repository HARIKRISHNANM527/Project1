"""
User Authentication Module
Handles user registration, login, and password management
"""

import sqlite3
import hashlib
import secrets
from datetime import datetime
from pathlib import Path
from config import Config

class UserAuth:
    def __init__(self):
        self.db_path = Config.DATABASE_PATH
        self.init_users_table()
    
    def init_users_table(self):
        """Initialize users table in database"""
        self.db_path.parent.mkdir(exist_ok=True)
        
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                salt TEXT NOT NULL,
                full_name TEXT,
                role TEXT DEFAULT 'user',
                is_active INTEGER DEFAULT 1,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                last_login TIMESTAMP
            )
        ''')
        
        # Create default admin user if not exists
        cursor.execute('SELECT COUNT(*) FROM users WHERE username = ?', ('admin',))
        if cursor.fetchone()[0] == 0:
            admin_salt = secrets.token_hex(32)
            admin_hash = self._hash_password('admin123', admin_salt)
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, salt, full_name, role)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', ('admin', 'admin@claimwatch.ai', admin_hash, admin_salt, 'Administrator', 'admin'))
        
        conn.commit()
        conn.close()
    
    def _hash_password(self, password, salt):
        """Hash password with salt using SHA-256"""
        return hashlib.sha256((password + salt).encode()).hexdigest()
    
    def register_user(self, username, email, password, full_name=None):
        """Register a new user"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Check if username or email already exists
            cursor.execute('SELECT username FROM users WHERE username = ? OR email = ?', 
                          (username, email))
            if cursor.fetchone():
                conn.close()
                return {
                    'success': False,
                    'message': 'Username or email already exists'
                }
            
            # Generate salt and hash password
            salt = secrets.token_hex(32)
            password_hash = self._hash_password(password, salt)
            
            # Insert new user
            cursor.execute('''
                INSERT INTO users (username, email, password_hash, salt, full_name)
                VALUES (?, ?, ?, ?, ?)
            ''', (username, email, password_hash, salt, full_name))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'User registered successfully'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Registration failed: {str(e)}'
            }
    
    def authenticate_user(self, username, password):
        """Authenticate user login"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Get user data
            cursor.execute('''
                SELECT id, username, password_hash, salt, full_name, role, is_active
                FROM users WHERE username = ?
            ''', (username,))
            
            user = cursor.fetchone()
            
            if not user:
                conn.close()
                return {
                    'success': False,
                    'message': 'Invalid username or password'
                }
            
            user_id, username, stored_hash, salt, full_name, role, is_active = user
            
            # Check if user is active
            if not is_active:
                conn.close()
                return {
                    'success': False,
                    'message': 'Account is disabled'
                }
            
            # Verify password
            password_hash = self._hash_password(password, salt)
            
            if password_hash != stored_hash:
                conn.close()
                return {
                    'success': False,
                    'message': 'Invalid username or password'
                }
            
            # Update last login
            cursor.execute('''
                UPDATE users SET last_login = ? WHERE id = ?
            ''', (datetime.now(), user_id))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'Login successful',
                'user': {
                    'id': user_id,
                    'username': username,
                    'full_name': full_name,
                    'role': role
                }
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Authentication failed: {str(e)}'
            }
    
    def get_user_by_username(self, username):
        """Get user information by username"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, username, email, full_name, role, is_active, created_at, last_login
                FROM users WHERE username = ?
            ''', (username,))
            
            user = cursor.fetchone()
            conn.close()
            
            if user:
                return {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2],
                    'full_name': user[3],
                    'role': user[4],
                    'is_active': user[5],
                    'created_at': user[6],
                    'last_login': user[7]
                }
            return None
            
        except Exception as e:
            print(f"Error getting user: {e}")
            return None
    
    def change_password(self, username, old_password, new_password):
        """Change user password"""
        try:
            # First authenticate with old password
            auth_result = self.authenticate_user(username, old_password)
            
            if not auth_result['success']:
                return {
                    'success': False,
                    'message': 'Current password is incorrect'
                }
            
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Generate new salt and hash
            new_salt = secrets.token_hex(32)
            new_hash = self._hash_password(new_password, new_salt)
            
            # Update password
            cursor.execute('''
                UPDATE users SET password_hash = ?, salt = ?
                WHERE username = ?
            ''', (new_hash, new_salt, username))
            
            conn.commit()
            conn.close()
            
            return {
                'success': True,
                'message': 'Password changed successfully'
            }
            
        except Exception as e:
            return {
                'success': False,
                'message': f'Password change failed: {str(e)}'
            }
    
    def get_all_users(self):
        """Get all users (admin only)"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('''
                SELECT id, username, email, full_name, role, is_active, created_at, last_login
                FROM users ORDER BY created_at DESC
            ''')
            
            users = cursor.fetchall()
            conn.close()
            
            return [
                {
                    'id': user[0],
                    'username': user[1],
                    'email': user[2],
                    'full_name': user[3],
                    'role': user[4],
                    'is_active': user[5],
                    'created_at': user[6],
                    'last_login': user[7]
                }
                for user in users
            ]
            
        except Exception as e:
            print(f"Error getting users: {e}")
            return []
