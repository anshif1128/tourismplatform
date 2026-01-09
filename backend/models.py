from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='tourist')  # tourist, guide, vendor, admin
    is_verified = db.Column(db.Boolean, default=False)
    blockchain_address = db.Column(db.String(255))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    itineraries = db.relationship('Itinerary', backref='user', lazy=True)
    bookings = db.relationship('Booking', backref='user', lazy=True)
    reviews = db.relationship('Review', backref='user', lazy=True)
    
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        return {
            'id': self.id,
            'username': self.username,
            'email': self.email,
            'role': self.role,
            'is_verified': self.is_verified,
            'blockchain_address': self.blockchain_address
        }

class Destination(db.Model):
    __tablename__ = 'destinations'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50))  # historical, cultural, eco-tourism, tribal
    latitude = db.Column(db.Float, nullable=False)
    longitude = db.Column(db.Float, nullable=False)
    address = db.Column(db.Text)
    images = db.Column(db.JSON)  # Array of image URLs
    ar_vr_url = db.Column(db.String(500))
    opening_hours = db.Column(db.JSON)
    entry_fee = db.Column(db.Float)
    rating = db.Column(db.Float, default=0.0)
    visit_count = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    itinerary_items = db.relationship('ItineraryItem', backref='destination', lazy=True)
    reviews = db.relationship('Review', backref='destination', lazy=True)

class Itinerary(db.Model):
    __tablename__ = 'itineraries'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    start_date = db.Column(db.Date, nullable=False)
    end_date = db.Column(db.Date, nullable=False)
    preferences = db.Column(db.JSON)  # budget, interests, etc.
    status = db.Column(db.String(20), default='draft')  # draft, active, completed
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    items = db.relationship('ItineraryItem', backref='itinerary', lazy=True, cascade='all, delete-orphan')

class ItineraryItem(db.Model):
    __tablename__ = 'itinerary_items'
    
    id = db.Column(db.Integer, primary_key=True)
    itinerary_id = db.Column(db.Integer, db.ForeignKey('itineraries.id'), nullable=False)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.id'), nullable=False)
    day = db.Column(db.Integer, nullable=False)
    order = db.Column(db.Integer, nullable=False)
    visit_time = db.Column(db.Time)
    notes = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Guide(db.Model):
    __tablename__ = 'guides'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    name = db.Column(db.String(200), nullable=False)
    languages = db.Column(db.JSON)  # Array of languages
    specializations = db.Column(db.JSON)  # historical, cultural, eco-tourism
    hourly_rate = db.Column(db.Float, nullable=False)
    rating = db.Column(db.Float, default=0.0)
    verification_status = db.Column(db.String(20), default='pending')  # pending, verified, rejected
    blockchain_certificate_hash = db.Column(db.String(255))
    bio = db.Column(db.Text)
    contact_info = db.Column(db.JSON)
    availability = db.Column(db.JSON)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Vendor(db.Model):
    __tablename__ = 'vendors'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True, nullable=False)
    business_name = db.Column(db.String(200), nullable=False)
    business_type = db.Column(db.String(50))  # handicrafts, homestay, restaurant, transport
    description = db.Column(db.Text)
    location = db.Column(db.JSON)  # {latitude, longitude, address}
    contact_info = db.Column(db.JSON)
    verification_status = db.Column(db.String(20), default='pending')
    blockchain_certificate_hash = db.Column(db.String(255))
    rating = db.Column(db.Float, default=0.0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    products = db.relationship('Product', backref='vendor', lazy=True)

class Product(db.Model):
    __tablename__ = 'products'
    
    id = db.Column(db.Integer, primary_key=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendors.id'), nullable=False)
    name = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text)
    category = db.Column(db.String(50))  # handicraft, homestay, event, eco-tourism
    price = db.Column(db.Float, nullable=False)
    images = db.Column(db.JSON)
    stock = db.Column(db.Integer, default=0)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    bookings = db.relationship('Booking', backref='product', lazy=True)

class Booking(db.Model):
    __tablename__ = 'bookings'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=True)
    guide_id = db.Column(db.Integer, db.ForeignKey('guides.id'), nullable=True)
    booking_type = db.Column(db.String(50))  # product, guide, transport
    booking_date = db.Column(db.Date, nullable=False)
    booking_time = db.Column(db.Time)
    quantity = db.Column(db.Integer, default=1)
    total_amount = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='pending')  # pending, confirmed, completed, cancelled
    blockchain_transaction_hash = db.Column(db.String(255))
    payment_status = db.Column(db.String(20), default='pending')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Review(db.Model):
    __tablename__ = 'reviews'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    destination_id = db.Column(db.Integer, db.ForeignKey('destinations.id'), nullable=True)
    guide_id = db.Column(db.Integer, db.ForeignKey('guides.id'), nullable=True)
    vendor_id = db.Column(db.Integer, db.ForeignKey('vendors.id'), nullable=True)
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    sentiment_score = db.Column(db.Float)  # -1 to 1
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Transport(db.Model):
    __tablename__ = 'transports'
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(200), nullable=False)
    transport_type = db.Column(db.String(50))  # bus, train, taxi, auto
    route = db.Column(db.JSON)  # Array of {latitude, longitude, name}
    schedule = db.Column(db.JSON)  # Timings
    fare = db.Column(db.Float)
    current_location = db.Column(db.JSON)  # {latitude, longitude}
    status = db.Column(db.String(20), default='active')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Analytics(db.Model):
    __tablename__ = 'analytics'
    
    id = db.Column(db.Integer, primary_key=True)
    metric_type = db.Column(db.String(50), nullable=False)  # destination_visits, bookings, revenue
    metric_value = db.Column(db.Float, nullable=False)
    meta_data = db.Column(db.JSON)  # Renamed from 'metadata' (SQLAlchemy reserved word)
    date = db.Column(db.Date, default=datetime.utcnow)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
