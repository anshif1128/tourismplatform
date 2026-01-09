import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';
import { useNavigate } from 'react-router-dom';

const Itinerary = () => {
  const { user, isAuthenticated } = useAuth();
  const navigate = useNavigate();
  const [itineraries, setItineraries] = useState([]);
  const [showGenerateForm, setShowGenerateForm] = useState(false);
  const [generating, setGenerating] = useState(false);
  const [selectedItinerary, setSelectedItinerary] = useState(null);
  const [formData, setFormData] = useState({
    name: '',
    start_date: '',
    end_date: '',
    preferences: {
      budget: '',
      interests: [],
      accommodation_type: ''
    }
  });

  useEffect(() => {
    if (isAuthenticated && user?.id) {
      fetchItineraries();
    }
  }, [isAuthenticated, user?.id]);

  const fetchItineraries = async () => {
    if (!user?.id) return;
    try {
      const response = await axios.get(`/api/itineraries?user_id=${user.id}`);
      setItineraries(response.data.itineraries || []);
    } catch (error) {
      console.error('Failed to fetch itineraries:', error);
    }
  };

  const handleStatusChange = async (itineraryId, newStatus) => {
    if (!user?.id) return;
    try {
      const response = await axios.put(`/api/itineraries/${itineraryId}`, {
        user_id: user.id,
        status: newStatus
      });
      
      // Update the itinerary in the list
      setItineraries(itineraries.map(it => 
        it.id === itineraryId ? response.data : it
      ));
      
      // Update selected itinerary if it's the one being changed
      if (selectedItinerary && selectedItinerary.id === itineraryId) {
        setSelectedItinerary(response.data);
      }
    } catch (error) {
      console.error('Failed to update itinerary status:', error);
      alert('Failed to update itinerary status. Please try again.');
    }
  };

  const handleDisplayItinerary = async (itineraryId) => {
    if (!user?.id) return;
    try {
      // Fetch full itinerary details with items
      const response = await axios.get(`/api/itineraries/${itineraryId}?user_id=${user.id}`);
      setSelectedItinerary(response.data);
    } catch (error) {
      console.error('Failed to fetch itinerary details:', error);
      alert('Failed to load itinerary details. Please try again.');
    }
  };

  const handleGenerate = async (e) => {
    e.preventDefault();
    if (!isAuthenticated || !user?.id) {
      alert('Please login to generate itinerary');
      return;
    }

    setGenerating(true);
    try {
      const response = await axios.post('/api/itineraries/generate', {
        ...formData,
        user_id: user.id
      });
      setItineraries([...itineraries, response.data]);
      setShowGenerateForm(false);
      setFormData({
        name: '',
        start_date: '',
        end_date: '',
        preferences: { budget: '', interests: [], accommodation_type: '' }
      });
    } catch (error) {
      console.error('Failed to generate itinerary:', error);
      const errorMessage = error.response?.data?.error || error.message || 'Failed to generate itinerary. Please try again.';
      alert(errorMessage);
    } finally {
      setGenerating(false);
    }
  };

  if (!isAuthenticated) {
    return (
      <div className="container">
        <div className="card">
          <h2>Login Required</h2>
          <p>Please login to access itinerary planning features.</p>
          <button
            className="btn btn-primary"
            onClick={() => navigate('/')}
          >
            Go to Login
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h1>My Itineraries</h1>
        <button
          className="btn btn-primary"
          onClick={() => setShowGenerateForm(!showGenerateForm)}
        >
          {showGenerateForm ? 'Cancel' : 'Generate AI Itinerary'}
        </button>
      </div>

      {showGenerateForm && (
        <div className="card mb-3">
          <h2>Generate AI-Powered Itinerary</h2>
          <form onSubmit={handleGenerate}>
            <div className="form-group">
              <label className="form-label">Itinerary Name</label>
              <input
                type="text"
                className="form-control"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                required
              />
            </div>
            <div className="grid grid-2">
              <div className="form-group">
                <label className="form-label">Start Date</label>
                <input
                  type="date"
                  className="form-control"
                  value={formData.start_date}
                  onChange={(e) => setFormData({ ...formData, start_date: e.target.value })}
                  required
                />
              </div>
              <div className="form-group">
                <label className="form-label">End Date</label>
                <input
                  type="date"
                  className="form-control"
                  value={formData.end_date}
                  onChange={(e) => setFormData({ ...formData, end_date: e.target.value })}
                  required
                />
              </div>
            </div>
            <div className="form-group">
              <label className="form-label">Budget (₹)</label>
              <input
                type="number"
                className="form-control"
                value={formData.preferences.budget}
                onChange={(e) => setFormData({
                  ...formData,
                  preferences: { ...formData.preferences, budget: e.target.value }
                })}
              />
            </div>
            <div className="form-group">
              <label className="form-label">Interests (comma-separated)</label>
              <input
                type="text"
                className="form-control"
                placeholder="e.g., historical, cultural, nature"
                onChange={(e) => setFormData({
                  ...formData,
                  preferences: {
                    ...formData.preferences,
                    interests: e.target.value.split(',').map(i => i.trim())
                  }
                })}
              />
            </div>
            <button
              type="submit"
              className="btn btn-primary"
              disabled={generating}
            >
              {generating ? 'Generating...' : 'Generate Itinerary'}
            </button>
          </form>
        </div>
      )}

      {itineraries.length === 0 ? (
        <div className="card">
          <p>No itineraries yet. Generate your first AI-powered itinerary!</p>
        </div>
      ) : (
        itineraries.map((itinerary) => (
          <div key={itinerary.id} id={`itinerary-${itinerary.id}`} className="card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start' }}>
              <div>
                <h3>{itinerary.name}</h3>
                <p>
                  <strong>Period:</strong> {itinerary.start_date} to {itinerary.end_date}
                </p>
                <p><strong>Status:</strong> {itinerary.status}</p>
              </div>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '0.5rem', alignItems: 'flex-end' }}>
                <span
                  className={`badge ${
                    itinerary.status === 'completed' ? 'badge-success' :
                    itinerary.status === 'active' ? 'badge-primary' : 'badge-secondary'
                  }`}
                  style={{
                    padding: '0.5rem 1rem',
                    borderRadius: '4px',
                    backgroundColor: itinerary.status === 'completed' ? '#27ae60' :
                      itinerary.status === 'active' ? '#3498db' : '#95a5a6',
                    color: 'white'
                  }}
                >
                  {itinerary.status}
                </span>
                <div style={{ display: 'flex', gap: '0.5rem', flexWrap: 'wrap' }}>
                  <button
                    className="btn btn-primary"
                    style={{ fontSize: '0.85rem', padding: '0.4rem 0.8rem' }}
                    onClick={() => handleDisplayItinerary(itinerary.id)}
                  >
                    Display
                  </button>
                </div>
              </div>
            </div>
            {itinerary.items && itinerary.items.length > 0 && (
              <div style={{ marginTop: '1.5rem' }}>
                <h4>Itinerary Details</h4>
                {Object.entries(
                  itinerary.items.reduce((acc, item) => {
                    if (!acc[item.day]) acc[item.day] = [];
                    acc[item.day].push(item);
                    return acc;
                  }, {})
                ).map(([day, items]) => (
                  <div key={day} style={{ marginTop: '1rem', padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
                    <h5>Day {day}</h5>
                    {items.map((item) => (
                      <div key={item.id} style={{ marginTop: '0.5rem', paddingLeft: '1rem' }}>
                        <p>
                          <strong>{item.visit_time || 'TBD'}</strong> - {item.destination?.name || 'Destination'}
                        </p>
                        {item.notes && <p style={{ color: '#666', fontSize: '0.9rem' }}>{item.notes}</p>}
                      </div>
                    ))}
                  </div>
                ))}
              </div>
            )}
          </div>
        ))
      )}

      {/* Detailed Itinerary Modal */}
      {selectedItinerary && (
        <div 
          style={{
            position: 'fixed',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: 'rgba(0, 0, 0, 0.5)',
            display: 'flex',
            justifyContent: 'center',
            alignItems: 'center',
            zIndex: 1000,
            padding: '2rem'
          }}
          onClick={() => setSelectedItinerary(null)}
        >
          <div 
            className="card"
            style={{
              maxWidth: '800px',
              width: '100%',
              maxHeight: '90vh',
              overflowY: 'auto',
              position: 'relative'
            }}
            onClick={(e) => e.stopPropagation()}
          >
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1.5rem' }}>
              <h2>{selectedItinerary.name}</h2>
              <button
                className="btn btn-secondary"
                onClick={() => setSelectedItinerary(null)}
                style={{ fontSize: '1.5rem', padding: '0.25rem 0.75rem', lineHeight: 1 }}
              >
                ×
              </button>
            </div>
            
            <div style={{ marginBottom: '1rem' }}>
              <p><strong>Period:</strong> {selectedItinerary.start_date} to {selectedItinerary.end_date}</p>
              <p><strong>Status:</strong> 
                <span
                  className={`badge ${
                    selectedItinerary.status === 'completed' ? 'badge-success' :
                    selectedItinerary.status === 'active' ? 'badge-primary' : 'badge-secondary'
                  }`}
                  style={{
                    marginLeft: '0.5rem',
                    padding: '0.25rem 0.75rem',
                    borderRadius: '4px',
                    backgroundColor: selectedItinerary.status === 'completed' ? '#27ae60' :
                      selectedItinerary.status === 'active' ? '#3498db' : '#95a5a6',
                    color: 'white'
                  }}
                >
                  {selectedItinerary.status}
                </span>
              </p>
              {selectedItinerary.preferences && (
                <div style={{ marginTop: '1rem' }}>
                  <strong>Preferences:</strong>
                  {selectedItinerary.preferences.budget && (
                    <p>Budget: ₹{selectedItinerary.preferences.budget}</p>
                  )}
                  {selectedItinerary.preferences.interests && selectedItinerary.preferences.interests.length > 0 && (
                    <p>Interests: {selectedItinerary.preferences.interests.join(', ')}</p>
                  )}
                  {selectedItinerary.preferences.accommodation_type && (
                    <p>Accommodation: {selectedItinerary.preferences.accommodation_type}</p>
                  )}
                </div>
              )}
            </div>

            {selectedItinerary.items && selectedItinerary.items.length > 0 ? (
              <div>
                <h3>Day-by-Day Itinerary</h3>
                {Object.entries(
                  selectedItinerary.items.reduce((acc, item) => {
                    if (!acc[item.day]) acc[item.day] = [];
                    acc[item.day].push(item);
                    return acc;
                  }, {})
                ).map(([day, items]) => (
                  <div 
                    key={day} 
                    style={{ 
                      marginTop: '1.5rem', 
                      padding: '1.5rem', 
                      backgroundColor: '#f8f9fa', 
                      borderRadius: '8px',
                      border: '1px solid #dee2e6'
                    }}
                  >
                    <h4 style={{ marginBottom: '1rem', color: '#3498db' }}>Day {day}</h4>
                    {items.map((item, index) => (
                      <div 
                        key={item.id} 
                        style={{ 
                          marginTop: index > 0 ? '1rem' : '0',
                          padding: '1rem',
                          backgroundColor: 'white',
                          borderRadius: '4px',
                          borderLeft: '4px solid #3498db'
                        }}
                      >
                        <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start' }}>
                          <div style={{ flex: 1 }}>
                            <p style={{ margin: 0, fontSize: '1.1rem', fontWeight: 'bold' }}>
                              {item.visit_time || 'TBD'} - {item.destination?.name || 'Destination'}
                            </p>
                            {item.destination && (
                              <p style={{ margin: '0.5rem 0 0 0', color: '#666', fontSize: '0.9rem' }}>
                                {item.destination.description || 'No description available'}
                              </p>
                            )}
                            {item.notes && (
                              <p style={{ margin: '0.5rem 0 0 0', color: '#555', fontStyle: 'italic' }}>
                                {item.notes}
                              </p>
                            )}
                          </div>
                          {item.destination && (
                            <div style={{ marginLeft: '1rem', textAlign: 'right' }}>
                              {item.destination.category && (
                                <span 
                                  style={{
                                    display: 'inline-block',
                                    padding: '0.25rem 0.5rem',
                                    backgroundColor: '#e9ecef',
                                    borderRadius: '4px',
                                    fontSize: '0.85rem',
                                    marginBottom: '0.5rem'
                                  }}
                                >
                                  {item.destination.category}
                                </span>
                              )}
                            </div>
                          )}
                        </div>
                      </div>
                    ))}
                  </div>
                ))}
              </div>
            ) : (
              <div style={{ padding: '2rem', textAlign: 'center', color: '#666' }}>
                <p>No itinerary items available for this plan.</p>
              </div>
            )}

            <div style={{ marginTop: '2rem', display: 'flex', gap: '1rem', justifyContent: 'flex-end' }}>
              <button
                className="btn btn-secondary"
                onClick={() => setSelectedItinerary(null)}
              >
                Close
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  );
};

export default Itinerary;
