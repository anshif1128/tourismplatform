import React from 'react';
import { Link } from 'react-router-dom';
import './Home.css';

const Home = () => {
  return (
    <div className="home-container">
      <section className="hero">
        <div className="hero-content">
          <h1>Welcome to Tamil Nadu Tourism</h1>
          <p>Discover the natural beauty, rich culture, and historical landmarks of Tamil Nadu</p>
          <div className="hero-buttons">
            <Link to="/destinations" className="btn btn-primary btn-large">
              Explore Destinations
            </Link>
            <Link to="/itinerary" className="btn btn-secondary btn-large">
              Plan Your Trip
            </Link>
          </div>
        </div>
      </section>

      <section className="features">
        <div className="container">
          <h2 className="section-title">Features</h2>
          <div className="grid grid-3">
            <div className="feature-card">
              <div className="feature-icon">🗺️</div>
              <h3>AI-Powered Itinerary</h3>
              <p>Get personalized travel plans powered by AI based on your preferences</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">💬</div>
              <h3>Multilingual Chatbot</h3>
              <p>Get instant help in Tamil, English, or Hindi for all your queries</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🔒</div>
              <h3>Blockchain Security</h3>
              <p>Secure transactions and verified guides/vendors with blockchain</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🗺️</div>
              <h3>Interactive Maps</h3>
              <p>Explore destinations with real-time location and transport info</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🛍️</div>
              <h3>Local Marketplace</h3>
              <p>Buy handicrafts, book homestays, and discover local experiences</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">📊</div>
              <h3>Analytics Dashboard</h3>
              <p>Comprehensive insights for tourism officials</p>
            </div>
          </div>
        </div>
      </section>

      <section className="stats">
        <div className="container">
          <div className="grid grid-4">
            <div className="stat-card">
              <h3>500+</h3>
              <p>Destinations</p>
            </div>
            <div className="stat-card">
              <h3>200+</h3>
              <p>Verified Guides</p>
            </div>
            <div className="stat-card">
              <h3>1000+</h3>
              <p>Local Vendors</p>
            </div>
            <div className="stat-card">
              <h3>50K+</h3>
              <p>Happy Tourists</p>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;
