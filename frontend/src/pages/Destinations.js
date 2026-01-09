import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';
import 'leaflet/dist/leaflet.css';
import L from 'leaflet';

// Fix for default marker icon
delete L.Icon.Default.prototype._getIconUrl;
L.Icon.Default.mergeOptions({
  iconRetinaUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon-2x.png',
  iconUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-icon.png',
  shadowUrl: 'https://cdnjs.cloudflare.com/ajax/libs/leaflet/1.9.4/images/marker-shadow.png',
});

const Destinations = () => {
  const [destinations, setDestinations] = useState([]);
  const [loading, setLoading] = useState(true);
  const [search, setSearch] = useState('');
  const [category, setCategory] = useState('');
  const [selectedDestination, setSelectedDestination] = useState(null);

  useEffect(() => {
    fetchDestinations();
  }, [category]);

  const fetchDestinations = async () => {
    try {
      const params = {};
      if (category) params.category = category;
      if (search) params.search = search;
      
      const response = await axios.get('/api/destinations', { params });
      setDestinations(response.data.destinations || []);
    } catch (error) {
      console.error('Failed to fetch destinations:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = (e) => {
    e.preventDefault();
    fetchDestinations();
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
      <h1>Destinations</h1>

      <div className="card mb-3">
        <form onSubmit={handleSearch} style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
          <input
            type="text"
            placeholder="Search destinations..."
            className="form-control"
            style={{ flex: 1, minWidth: '200px' }}
            value={search}
            onChange={(e) => setSearch(e.target.value)}
          />
          <select
            className="form-control"
            style={{ minWidth: '150px' }}
            value={category}
            onChange={(e) => setCategory(e.target.value)}
          >
            <option value="">All Categories</option>
            <option value="historical">Historical</option>
            <option value="cultural">Cultural</option>
            <option value="eco-tourism">Eco-Tourism</option>
            <option value="tribal">Tribal</option>
          </select>
          <button type="submit" className="btn btn-primary">Search</button>
        </form>
      </div>

      <div className="grid grid-2">
        <div>
          {destinations.length === 0 ? (
            <div className="card">
              <p>No destinations found. Try adjusting your search.</p>
            </div>
          ) : (
            destinations.map((dest) => (
              <div
                key={dest.id}
                className="card"
                style={{
                  cursor: 'pointer',
                  border: selectedDestination?.id === dest.id ? '2px solid #3498db' : '1px solid #ddd'
                }}
                onClick={() => setSelectedDestination(dest)}
              >
                <h3>{dest.name}</h3>
                <p className="text-muted" style={{ marginBottom: '0.5rem' }}>
                  {dest.category}
                </p>
                <p>{dest.description}</p>
                <div style={{ marginTop: '1rem' }}>
                  <strong>Rating:</strong> ⭐ {dest.rating || 'N/A'} | 
                  <strong> Visits:</strong> {dest.visit_count || 0}
                </div>
                {dest.entry_fee > 0 && (
                  <div><strong>Entry Fee:</strong> ₹{dest.entry_fee}</div>
                )}
                {dest.ar_vr_url && (
                  <a
                    href={dest.ar_vr_url}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="btn btn-primary mt-2"
                  >
                    View AR/VR Preview
                  </a>
                )}
              </div>
            ))
          )}
        </div>

        <div>
          {selectedDestination ? (
            <div className="card">
              <h3>{selectedDestination.name}</h3>
              <div className="map-container">
                <MapContainer
                  center={[selectedDestination.latitude, selectedDestination.longitude]}
                  zoom={13}
                  style={{ height: '100%', width: '100%' }}
                >
                  <TileLayer
                    url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
                    attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors'
                  />
                  <Marker
                    position={[selectedDestination.latitude, selectedDestination.longitude]}
                  >
                    <Popup>{selectedDestination.name}</Popup>
                  </Marker>
                </MapContainer>
              </div>
              <div style={{ marginTop: '1rem' }}>
                <p><strong>Address:</strong> {selectedDestination.address || 'N/A'}</p>
                <p><strong>Coordinates:</strong> {selectedDestination.latitude}, {selectedDestination.longitude}</p>
              </div>
            </div>
          ) : (
            <div className="card">
              <p>Select a destination to view on map</p>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Destinations;
