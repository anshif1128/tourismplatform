import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

const Marketplace = () => {
  const { isAuthenticated } = useAuth();
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [category, setCategory] = useState('');
  const [search, setSearch] = useState('');

  useEffect(() => {
    fetchProducts();
  }, [category]);

  const fetchProducts = async () => {
    try {
      const params = {};
      if (category) params.category = category;
      if (search) params.search = search;
      
      const response = await axios.get('/api/products', { params });
      setProducts(response.data.products || []);
    } catch (error) {
      console.error('Failed to fetch products:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleBook = async (productId) => {
    if (!isAuthenticated) {
      alert('Please login to book products');
      return;
    }

    try {
      const response = await axios.post('/api/bookings', {
        product_id: productId,
        booking_type: 'product',
        booking_date: new Date().toISOString().split('T')[0],
        quantity: 1,
        total_amount: products.find(p => p.id === productId)?.price || 0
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
      <h1>Local Marketplace</h1>
      <p>Discover handicrafts, homestays, events, and eco-tourism experiences</p>

      <div className="card mb-3">
        <form onSubmit={(e) => { e.preventDefault(); fetchProducts(); }} style={{ display: 'flex', gap: '1rem', flexWrap: 'wrap' }}>
          <input
            type="text"
            placeholder="Search products..."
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
            <option value="handicraft">Handicrafts</option>
            <option value="homestay">Homestays</option>
            <option value="event">Events</option>
            <option value="eco-tourism">Eco-Tourism</option>
          </select>
          <button type="submit" className="btn btn-primary">Search</button>
        </form>
      </div>

      {products.length === 0 ? (
        <div className="card">
          <p>No products found. Try adjusting your search.</p>
        </div>
      ) : (
        <div className="grid grid-3">
          {products.map((product) => (
            <div key={product.id} className="card">
              {product.images && product.images.length > 0 && (
                <img
                  src={product.images[0]}
                  alt={product.name}
                  style={{
                    width: '100%',
                    height: '200px',
                    objectFit: 'cover',
                    borderRadius: '4px',
                    marginBottom: '1rem'
                  }}
                />
              )}
              <h3>{product.name}</h3>
              <p className="text-muted" style={{ marginBottom: '0.5rem' }}>
                {product.category}
              </p>
              <p style={{ marginBottom: '1rem', color: '#666' }}>
                {product.description}
              </p>
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
                <div>
                  <strong style={{ fontSize: '1.25rem', color: '#27ae60' }}>
                    ₹{product.price}
                  </strong>
                  {product.vendor && (
                    <p style={{ fontSize: '0.875rem', color: '#666', marginTop: '0.25rem' }}>
                      by {product.vendor.business_name} ⭐ {product.vendor.rating || 'N/A'}
                    </p>
                  )}
                </div>
                <button
                  className="btn btn-primary"
                  onClick={() => handleBook(product.id)}
                  disabled={!product.stock || product.stock === 0}
                >
                  {product.stock > 0 ? 'Book Now' : 'Out of Stock'}
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
};

export default Marketplace;
