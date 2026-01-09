# Quick Setup Guide

This is a quick setup guide for the Tamil Nadu Tourism Platform. For detailed documentation, see README.md.

## Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- npm or yarn

## Quick Start

### 1. Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file (copy from .env.example and update values)
cp .env.example .env

# Update .env with your configuration:
# - DATABASE_URL: PostgreSQL connection string
# - OPENAI_API_KEY: Your OpenAI API key (optional for development)
# - JWT_SECRET_KEY: Random secret key
# - SECRET_KEY: Random secret key

# Create database
createdb tourism_db
# Or using psql:
# psql -c "CREATE DATABASE tourism_db;"

# Run the application
python app.py
```

The backend will run on `http://localhost:5000`

### 2. Frontend Setup

```bash
# Navigate to frontend (in a new terminal)
cd frontend

# Install dependencies
npm install

# Start development server
npm start
```

The frontend will run on `http://localhost:3000`

## First Steps

1. **Register a user**: Click "Login / Register" in the navbar
2. **Explore destinations**: Navigate to Destinations page
3. **Generate itinerary**: Login and use the Itinerary page to generate an AI-powered itinerary
4. **Browse marketplace**: Check out local products and services
5. **Find guides**: Look for verified tour guides
6. **Try chatbot**: Click the chat button (bottom right) for assistance

## Admin Access

To access the analytics dashboard:

1. Register a user with role "admin" (or update database directly)
2. Login with admin credentials
3. Navigate to Analytics page

## Common Issues

### Backend won't start
- Check if PostgreSQL is running
- Verify DATABASE_URL in .env is correct
- Ensure all dependencies are installed

### Frontend won't start
- Check if Node.js version is 16+
- Delete node_modules and reinstall: `rm -rf node_modules && npm install`
- Check if backend is running on port 5000

### Database errors
- Ensure PostgreSQL is installed and running
- Verify database exists: `psql -l`
- Check database permissions

### AI features not working
- OpenAI API key is optional for development
- Without API key, the system uses rule-based fallbacks
- For full AI features, add your OpenAI API key to .env

### Blockchain features
- Blockchain features use mock hashes in development
- For production, configure BLOCKCHAIN_RPC_URL to a real Ethereum node
- Or use a testnet like Sepolia or Mumbai (Polygon)

## Development Tips

1. Backend uses Flask debug mode by default (auto-reload on changes)
2. Frontend uses React hot reload
3. Check browser console for frontend errors
4. Check terminal for backend errors
5. Use browser DevTools Network tab to inspect API calls

## Testing

```bash
# Backend tests (to be implemented)
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

## Production Build

```bash
# Frontend production build
cd frontend
npm run build

# Backend (use gunicorn or similar)
cd backend
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Next Steps

- Add sample data to database
- Configure production environment variables
- Set up SSL/TLS certificates
- Configure domain and DNS
- Set up monitoring and logging
- Deploy to cloud platform (AWS, Azure, GCP, etc.)
