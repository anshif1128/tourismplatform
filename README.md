# Tamil Nadu Tourism Platform

An AI-powered digital tourism platform for Tamil Nadu featuring personalized itinerary planning, multilingual chatbot assistance, blockchain-enabled secure transactions, interactive maps, and comprehensive analytics.

## Features

### 🎯 Core Features
- **AI-Based Personalized Itinerary Planning**: Generate personalized travel plans using AI based on user preferences
- **Multilingual Chatbot Assistance**: Chatbot supporting Tamil, English, and Hindi for tourist queries
- **Blockchain-Enabled Secure Transactions**: Secure payment processing with blockchain verification for guides and vendors
- **Interactive Maps & AR/VR Previews**: Explore destinations with interactive maps and AR/VR previews
- **Real-Time Transport & Location Info**: Geo-location services for real-time transport and location information
- **Local Marketplace**: Integrated marketplace for tribal handicrafts, events, homestays, and ecotourism
- **AI-Driven Feedback Analysis**: Sentiment analysis on reviews for continuous improvement
- **Analytics Dashboard**: Comprehensive analytics dashboard for tourism officials

## Tech Stack

### Backend
- **Framework**: Flask (Python)
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Authentication**: JWT (Flask-JWT-Extended)
- **AI Services**: OpenAI API (GPT-3.5-turbo), TextBlob (Sentiment Analysis)
- **Blockchain**: Web3.py (Ethereum blockchain integration)
- **Geo-location**: Geopy

### Frontend
- **Framework**: React 18
- **Routing**: React Router DOM
- **HTTP Client**: Axios
- **Maps**: React Leaflet (OpenStreetMap)
- **Charts**: Recharts
- **Styling**: Custom CSS

## Project Structure

```
SIH/
├── backend/
│   ├── routes/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── destinations.py
│   │   ├── itineraries.py
│   │   ├── guides.py
│   │   ├── vendors.py
│   │   ├── products.py
│   │   ├── bookings.py
│   │   ├── reviews.py
│   │   ├── transport.py
│   │   ├── chatbot.py
│   │   ├── analytics.py
│   │   └── blockchain.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── ai_service.py
│   │   └── blockchain_service.py
│   ├── models.py
│   ├── config.py
│   ├── app.py
│   └── requirements.txt
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.js
│   │   │   ├── LoginModal.js
│   │   │   └── Chatbot.js
│   │   ├── context/
│   │   │   └── AuthContext.js
│   │   ├── pages/
│   │   │   ├── Home.js
│   │   │   ├── Destinations.js
│   │   │   ├── Itinerary.js
│   │   │   ├── Marketplace.js
│   │   │   ├── Guides.js
│   │   │   ├── Bookings.js
│   │   │   └── Analytics.js
│   │   ├── App.js
│   │   ├── App.css
│   │   ├── index.js
│   │   └── index.css
│   └── package.json
└── README.md
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+
- PostgreSQL 12+
- npm or yarn

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   
   # On Windows
   venv\Scripts\activate
   
   # On Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   Create a `.env` file in the backend directory:
   ```env
   FLASK_APP=app.py
   FLASK_ENV=development
   SECRET_KEY=your-secret-key-here
   DATABASE_URL=postgresql://user:password@localhost:5432/tourism_db
   JWT_SECRET_KEY=your-jwt-secret-key-here
   OPENAI_API_KEY=your-openai-api-key-here
   BLOCKCHAIN_RPC_URL=http://localhost:8545
   BLOCKCHAIN_PRIVATE_KEY=your-blockchain-private-key-here
   MAP_API_KEY=your-map-api-key-here
   ```

5. **Create PostgreSQL database**:
   ```bash
   createdb tourism_db
   ```
   Or using psql:
   ```sql
   CREATE DATABASE tourism_db;
   ```

6. **Initialize database**:
   ```bash
   python app.py
   ```
   This will create all necessary tables.

7. **Run database migrations** (optional):
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

8. **Start the backend server**:
   ```bash
   python app.py
   ```
   The backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```
   The frontend will run on `http://localhost:3000`

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login user
- `GET /api/auth/profile` - Get user profile (protected)

### Destinations
- `GET /api/destinations` - Get all destinations (with filters)
- `GET /api/destinations/<id>` - Get destination details
- `POST /api/destinations` - Create destination (protected)
- `GET /api/destinations/<id>/nearby` - Get nearby destinations

### Itineraries
- `GET /api/itineraries` - Get user itineraries (protected)
- `GET /api/itineraries/<id>` - Get itinerary details (protected)
- `POST /api/itineraries` - Create itinerary (protected)
- `POST /api/itineraries/generate` - Generate AI itinerary (protected)
- `PUT /api/itineraries/<id>` - Update itinerary (protected)

### Guides
- `GET /api/guides` - Get all guides (with filters)
- `GET /api/guides/<id>` - Get guide details
- `POST /api/guides` - Create guide profile (protected)
- `POST /api/guides/<id>/verify` - Verify guide (protected, admin)

### Vendors & Products
- `GET /api/vendors` - Get all vendors
- `GET /api/vendors/<id>` - Get vendor details
- `POST /api/vendors` - Create vendor profile (protected)
- `GET /api/products` - Get all products (with filters)
- `GET /api/products/<id>` - Get product details
- `POST /api/products` - Create product (protected)

### Bookings
- `GET /api/bookings` - Get user bookings (protected)
- `GET /api/bookings/<id>` - Get booking details (protected)
- `POST /api/bookings` - Create booking (protected)

### Reviews
- `GET /api/reviews` - Get reviews (with filters)
- `POST /api/reviews` - Create review (protected)

### Transport
- `GET /api/transport` - Get transport options
- `GET /api/transport/<id>` - Get transport details
- `POST /api/transport/route` - Get route between points

### Chatbot
- `POST /api/chatbot` - Chat with AI assistant

### Analytics
- `GET /api/analytics/dashboard` - Get analytics dashboard (protected, admin)
- `GET /api/analytics/trends` - Get trend data (protected, admin)

### Blockchain
- `GET /api/blockchain/verify-certificate/<hash>` - Verify certificate
- `GET /api/blockchain/transaction/<hash>` - Get transaction details

## Usage

### User Roles

1. **Tourist**: Browse destinations, generate itineraries, book guides/products, leave reviews
2. **Guide**: Create guide profile, manage availability, accept bookings
3. **Vendor**: Create vendor profile, list products, manage inventory
4. **Admin**: Access analytics dashboard, verify guides/vendors

### Generating AI Itinerary

1. Login as a tourist
2. Navigate to Itinerary page
3. Click "Generate AI Itinerary"
4. Fill in:
   - Itinerary name
   - Start and end dates
   - Budget (optional)
   - Interests (optional, comma-separated)
5. Click "Generate Itinerary"
6. AI will create a personalized itinerary based on your preferences

### Booking Process

1. Browse guides or products
2. Click "Book Guide" or "Book Now"
3. Provide booking details (date, time, quantity)
4. Payment is processed via blockchain
5. Receive confirmation with transaction hash

### Analytics Dashboard

1. Login as admin
2. Navigate to Analytics page
3. View:
   - Total visitors and bookings
   - Revenue statistics
   - Sentiment analysis
   - Top destinations, guides, and vendors
   - Trend charts

## Configuration

### AI Services

The platform uses OpenAI GPT-3.5-turbo for:
- Itinerary generation
- Chatbot responses

For production, ensure you have a valid OpenAI API key. The service will fall back to rule-based responses if the API key is not configured.

### Blockchain

The platform uses Web3.py for blockchain integration. Configure:
- `BLOCKCHAIN_RPC_URL`: Ethereum node RPC URL
- `BLOCKCHAIN_PRIVATE_KEY`: Private key for transactions

For development, mock blockchain hashes are generated. For production, deploy smart contracts on Ethereum or Polygon.

### Maps

The platform uses OpenStreetMap via Leaflet for maps. For production, consider:
- Google Maps API
- Mapbox API
- Here Maps API

Update the TileLayer URL in `Destinations.js` for different map providers.

## Development

### Running Tests

```bash
# Backend tests (to be implemented)
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

### Building for Production

```bash
# Frontend build
cd frontend
npm run build

# Backend (no build step required for Python)
# Use gunicorn or similar for production
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Future Enhancements

- [ ] Mobile app (React Native)
- [ ] AR/VR integration with WebXR
- [ ] Real-time notifications
- [ ] Payment gateway integration
- [ ] Email/SMS notifications
- [ ] Advanced analytics with ML models
- [ ] Multi-language support expansion
- [ ] Social media integration
- [ ] Tour package deals
- [ ] Weather integration

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Submit a pull request

## License

This project is developed for Tamil Nadu Tourism Department as part of Smart India Hackathon.

## Contact

For questions or support, please contact the development team.

## Notes

- This is a prototype/demo version. Production deployment requires:
  - Secure API key management
  - Database backups
  - SSL/TLS certificates
  - Rate limiting
  - Input validation and sanitization
  - Error logging and monitoring
  - Load balancing for high traffic
