# Database Setup Guide

## Option 1: PostgreSQL (Production-ready)

### Step 1: Install PostgreSQL
- Download and install PostgreSQL from: https://www.postgresql.org/download/windows/
- During installation, remember the password you set for the `postgres` user

### Step 2: Create the Database

Open Command Prompt or PowerShell and run:

```bash
# Using psql command line
psql -U postgres
```

Then in the PostgreSQL prompt:
```sql
CREATE DATABASE tourism_db;
\q
```

**OR** using a single command:
```bash
createdb -U postgres tourism_db
```

**OR** using pgAdmin (GUI tool):
1. Open pgAdmin
2. Right-click on "Databases"
3. Select "Create" > "Database"
4. Name it `tourism_db`
5. Click "Save"

### Step 3: Create .env file

Create a file named `.env` in the `backend` directory:

```env
FLASK_APP=app.py
FLASK_ENV=development
SECRET_KEY=your-secret-key-here-change-in-production
DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/tourism_db
JWT_SECRET_KEY=your-jwt-secret-key-here
GEMINI_API_KEY=your-gemini-api-key-here-optional
BLOCKCHAIN_RPC_URL=http://localhost:8545
BLOCKCHAIN_PRIVATE_KEY=your-blockchain-private-key-here-optional
```

Replace `YOUR_PASSWORD` with the PostgreSQL password you set during installation.

## Option 2: SQLite (Quick Start for Development)

If you want to test the app quickly without installing PostgreSQL, you can use SQLite instead.

### Modify config.py to use SQLite:

The config already has a fallback, but to explicitly use SQLite, update `backend/config.py`:

```python
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///tourism.db'
```

**OR** create a `.env` file with:
```env
DATABASE_URL=sqlite:///tourism.db
```

With SQLite:
- No need to create a database manually
- The database file (`tourism.db`) will be created automatically in the backend directory
- Perfect for development and testing
- **Note**: Not recommended for production

## Verify Database Setup

After setting up the database, run:
```bash
python app.py
```

If everything is configured correctly, the app should start and create all tables automatically. You should see output like:
```
 * Running on http://0.0.0.0:5000
 * Debug mode: on
```

If you see database connection errors, check:
1. PostgreSQL is running (check services)
2. DATABASE_URL in .env is correct
3. Database `tourism_db` exists
4. Username and password are correct
