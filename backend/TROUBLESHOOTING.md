# Troubleshooting Registration Issues

## Common Issues and Solutions

### 1. Registration Fails Silently
**Symptom:** No error message, but registration doesn't complete.

**Possible Causes:**
- Database not initialized
- Database connection error
- CORS issues
- Network error

**Solution:**
1. Check if the backend server is running: `python app.py`
2. Check browser console for errors (F12 → Console)
3. Check Network tab to see the actual HTTP response
4. Test the health endpoint: `http://localhost:5000/api/health`

### 2. "Missing required fields" Error
**Symptom:** Error message saying required fields are missing.

**Possible Causes:**
- JSON not being sent correctly
- Content-Type header not set

**Solution:**
- Check that the frontend is sending `Content-Type: application/json`
- Verify that all fields (username, email, password) are filled

### 3. Database Connection Error
**Symptom:** Error message about database connection.

**Possible Causes:**
- SQLite database file doesn't exist or is locked
- PostgreSQL not running
- Wrong database URL in config

**Solution:**
1. Check `backend/config.py` for correct `DATABASE_URL`
2. For SQLite, ensure write permissions in the backend directory
3. For PostgreSQL, ensure the service is running:
   ```bash
   # Windows
   services.msc  # Find PostgreSQL service
   
   # Linux/Mac
   sudo systemctl status postgresql
   ```

### 4. "Username already exists" / "Email already exists"
**Symptom:** Error when trying to register with existing credentials.

**Solution:**
- Use a different username or email
- Or login with existing credentials instead

### 5. CORS Errors
**Symptom:** Browser console shows CORS policy errors.

**Solution:**
- Make sure Flask-CORS is installed: `pip install Flask-CORS`
- Verify `CORS(app)` is called in `app.py`
- Check that frontend is using the correct backend URL

### 6. Password Too Short
**Symptom:** Error about password length.

**Solution:**
- Passwords must be at least 6 characters long

## Debugging Steps

1. **Check Backend Logs:**
   ```bash
   cd backend
   python app.py
   ```
   Look for error messages when you try to register.

2. **Check Database Tables:**
   ```python
   python
   >>> from app import create_app
   >>> from models import db, User
   >>> app = create_app()
   >>> with app.app_context():
   ...     print(User.query.count())  # Should show number of users
   ```

3. **Test Registration with curl:**
   ```bash
   curl -X POST http://localhost:5000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{"username":"testuser","email":"test@example.com","password":"password123"}'
   ```

4. **Check Browser Network Tab:**
   - Open Developer Tools (F12)
   - Go to Network tab
   - Try to register
   - Click on the `/api/auth/register` request
   - Check:
     - Status code (should be 201 for success)
     - Request payload (should have username, email, password)
     - Response (should have access_token and user data)

5. **Check Browser Console:**
   - Look for JavaScript errors
   - Check if axios requests are being made correctly

## Quick Fixes

### If Database Tables Don't Exist:
```bash
cd backend
python
>>> from app import create_app
>>> from models import db
>>> app = create_app()
>>> with app.app_context():
...     db.create_all()
...     print("Tables created!")
```

### If You Need to Reset Database:
**SQLite:**
```bash
cd backend
rm tourism.db  # Delete the database file
python app.py  # Will create a new one
```

**PostgreSQL:**
```sql
DROP DATABASE tourism_db;
CREATE DATABASE tourism_db;
```

## Still Having Issues?

1. Check that all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure Flask server is running on port 5000

3. Check that frontend is pointing to correct backend URL (default: `http://localhost:5000`)

4. Verify database configuration in `.env` or `config.py`

5. Check server logs for detailed error messages
