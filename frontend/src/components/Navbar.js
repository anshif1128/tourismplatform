import React, { useState } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../context/AuthContext';
import LoginModal from './LoginModal';

const Navbar = () => {
  const { user, logout, isAuthenticated } = useAuth();
  const [showLogin, setShowLogin] = useState(false);
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate('/');
  };

  return (
    <>
      <nav className="navbar">
        <Link to="/" className="navbar-brand">
          🏛️ Tamil Nadu Tourism
        </Link>
        <ul className="navbar-nav">
          <li>
            <Link to="/" className="nav-link">Home</Link>
          </li>
          <li>
            <Link to="/destinations" className="nav-link">Destinations</Link>
          </li>
          <li>
            <Link to="/itinerary" className="nav-link">Itinerary</Link>
          </li>
          <li>
            <Link to="/marketplace" className="nav-link">Marketplace</Link>
          </li>
          <li>
            <Link to="/guides" className="nav-link">Guides</Link>
          </li>
          {isAuthenticated && (
            <>
              <li>
                <Link to="/bookings" className="nav-link">My Bookings</Link>
              </li>
              {user?.role === 'admin' && (
                <li>
                  <Link to="/analytics" className="nav-link">Analytics</Link>
                </li>
              )}
            </>
          )}
          {isAuthenticated ? (
            <li>
              <div style={{ display: 'flex', alignItems: 'center', gap: '1rem' }}>
                <span>Welcome, {user?.username}</span>
                <button onClick={handleLogout} className="btn btn-secondary">
                  Logout
                </button>
              </div>
            </li>
          ) : (
            <li>
              <button
                onClick={() => setShowLogin(true)}
                className="btn btn-primary"
              >
                Login / Register
              </button>
            </li>
          )}
        </ul>
      </nav>
      {showLogin && <LoginModal onClose={() => setShowLogin(false)} />}
    </>
  );
};

export default Navbar;
