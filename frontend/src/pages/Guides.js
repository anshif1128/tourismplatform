import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

const Guides = () => {
  const { isAuthenticated } = useAuth();
  const [guides, setGuides] = useState([]);
  const [loading, setLoading] = useState(true);
  const [filters, setFilters] = useState({
    language: '',
    specialization: '',
    verified_only: false
  });

  useEffect(() => {
    fetchGuides();
  }, [filters]);

  const fetchGuides = async () => {
    try {
      const params = {};
      if (filters.language) params.language = filters.language;
      if (filters.specialization) params.specialization = filters.specialization;
      if (filters.verified_only) params.verified_only = 'true';
      
      const response = await axios.get('/api/guides', { params });
      setGuides(response.data.guides || []);
    } catch (error) {
      console.error('Failed to fetch guides:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleBook = async (guideId) => {
    if (!isAuthenticated) {
      alert('Please login to book guides');
      return;
    }

    const guide = guides.find(g => g.id === guideId);
    const hours = prompt('Enter number of hours:', '4');
    if (!hours) return;

    try {
      const response = await axios.post('/api/bookings', {
        guide_id: guideId,
        booking_type: 'guide',
        booking_date: new Date().toISOString().split('T')[0],
        quantity: parseInt(hours),
        total_amount: guide.hourly_rate * parseInt(hours)
      });
      alert('Booking successful! Check your bookings page.');
    } catch (error) {
      console.error('Booking failed:', error);
      alert('Booking failed. Please try again.');
    }
  };

  if (loading) {
    return (
      <div className="container">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="container">
      <h1>Tour Guides</h1>
      <p>Find verified local guides for your Tamil Nadu adventure</p>

      <div className="card mb-3">
        <div style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap', alignItems: 'center' }}>
          <select
            className="form-control"
            style={{ minWidth: '150px' }}
            value={filters.language}
            onChange={(e) => setFilters({ ...filters, language: e.target.value })}
          >
            <option value="">All Languages</option>
            <option value="tamil">Tamil</option>
            <option value="english">English</option>
            <option value="hindi">Hindi</option>
          </select>
          <select
            className="form-control"
            style={{ minWidth: '150px' }}
            value={filters.specialization}
            onChange={(e) => setFilters({ ...filters, specialization: e.target.value })}
          >
            <option value="">All Specializations</option>
            <option value="historical">Historical</option>
            <option value="cultural">Cultural</option>
            <option value="eco-tourism">Eco-Tourism</option>
          </select>
          <label style={{ display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
            <input
              type="checkbox"
              checked={filters.verified_only}
              onChange={(e) => setFilters({ ...filters, verified_only: e.target.checked })}
            />
            Verified Only
          </label>
        </div>
      </div>

      {guides.length === 0 ? (
        <div className="card">
          <p>No guides found. Try adjusting your filters.</p>
        </div>
      ) : (
        <div className="grid grid-2">
          {guides.map((guide) => (
            <div key={guide.id} className="card">
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '1rem' }}>
                <div>
                  <h3>{guide.name}</h3>
                  {guide.verification_status === 'verified' && (
                    <span style={{
                      display: 'inline-block',
                      padding: '0.25rem 0.5rem',
                      backgroundColor: '#27ae60',
                      color: 'white',
                      borderRadius: '4px',
                      fontSize: '0.75rem',
                      marginTop: '0.5rem'
                    }}>
                      ✓ Verified
                    </span>
                  )}
                </div>
                <div style={{ textAlign: 'right' }}>
                  <div style={{ fontSize: '1.25rem', fontWeight: 'bold', color: '#27ae60' }}>
                    ₹{guide.hourly_rate}/hr
                  </div>
                  <div>⭐ {guide.rating || 'N/A'}</div>
                </div>
              </div>
              
              <div style={{ marginBottom: '1rem' }}>
                <p><strong>Languages:</strong> {guide.languages?.join(', ') || 'N/A'}</p>
                <p><strong>Specializations:</strong> {guide.specializations?.join(', ') || 'N/A'}</p>
                {guide.blockchain_certificate_hash && (
                  <p style={{ fontSize: '0.875rem', color: '#666' }}>
                    <strong>Blockchain Verified:</strong> {guide.blockchain_certificate_hash.substring(0, 20)}...
                  </p>
                )}
              </div>

              <button
                className="btn btn-primary"
                onClick={() => handleBook(guide.id)}
                style={{ width: '100%' }}
              >
                Book Guide
              </button>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Guides;
