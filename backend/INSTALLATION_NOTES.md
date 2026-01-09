# Installation Notes for Python 3.13 on Windows

## Issue Summary

You're encountering installation errors because several packages in `requirements.txt` don't have pre-built wheels for **Python 3.13 on Windows** yet. These packages are trying to build from source, which requires a C compiler (Visual Studio Build Tools).

## Affected Packages

1. **psycopg2-binary==2.9.9** - Fixed by updating to `>=2.9.9` (installed 2.9.11)
2. **pandas==2.1.3** - Fixed by updating to `>=2.2.0` (installed 2.3.3)
3. **numpy==1.26.2** - Fixed by updating to `>=1.26.0` (installed 2.4.0)
4. **Pillow==10.1.0** - Fixed by updating to `>=10.2.0` (installed 12.1.0)
5. **web3==6.11.3** - Dependencies `lru-dict` and `ckzg` require compilation

## Solutions

### Option 1: Install Most Packages (Recommended for Development)

Install all packages except web3 first:

```bash
pip install Flask==3.0.0 Flask-SQLAlchemy==3.1.1 Flask-CORS==4.0.0 Flask-JWT-Extended==4.6.0
pip install psycopg2-binary>=2.9.9 python-dotenv==1.0.0 openai==1.3.0
pip install geopy==2.4.1 requests==2.31.0 nltk==3.8.1 textblob==0.17.1
pip install pandas>=2.2.0 numpy>=1.26.0 Pillow>=10.2.0 bcrypt==4.1.1 flask-migrate==4.0.5
```

The blockchain features will use mock implementations without web3. This is fine for development and testing.

### Option 2: Install Visual Studio Build Tools

If you need full blockchain functionality:

1. Install **Visual Studio Build Tools 2019 or later**:
   - Download from: https://visualstudio.microsoft.com/downloads/#build-tools-for-visual-studio-2022
   - Install "Desktop development with C++" workload

2. Then install all requirements:
   ```bash
   pip install -r requirements.txt
   ```

### Option 3: Use Python 3.11 or 3.12 (Easiest)

Python 3.13 is very new. For better compatibility:

1. Install Python 3.11 or 3.12 from python.org
2. Create a new virtual environment with that version
3. Install all requirements normally

## Current Status

The requirements.txt has been updated to use more flexible version constraints that work with Python 3.13. Most packages should install successfully except for web3 dependencies.

## Blockchain Functionality

Even without web3 installed, the application will work with mock blockchain implementations:
- Guide/vendor verification will use hash-based mock certificates
- Transactions will use mock transaction hashes
- All other features will work normally

For production deployment, you'll want to install web3 with proper blockchain setup.
