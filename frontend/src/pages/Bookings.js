import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';

const Bookings = () => {
  const { isAuthenticated } = useAuth();
  const [bookings, setBookings] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    if (isAuthenticated) {
      fetchBookings();
    }
  }, [isAuthenticated]);

  const fetchBookings = async () => {
    try {
      const response = await axios.get('/api/bookings');
      setBookings(response.data.bookings || []);
    } catch (error) {
      console.error('Failed to fetch bookings:', error);
    } finally {
      setLoading(false);
    }
  };

  if (!isAuthenticated) {
    return (
      <div className="container">
        <div className="card">
          <h2>Login Required</h2>
          <p>Please login to view your bookings.</p>
        </div>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="container">
        <div className="spinner"></div>
      </div>
    );
  }

  return (
    <div className="container">
      <h1>My Bookings</h1>

      {bookings.length === 0 ? (
        <div className="card">
          <p>No bookings yet. Start exploring and make your first booking!</p>
        </div>
      ) : (
        bookings.map((booking) => (
          <div key={booking.id} className="card">
            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start', marginBottom: '1rem' }}>
              <div>
                <h3>Booking #{booking.id}</h3>
                <p><strong>Type:</strong> {booking.booking_type}</p>
                <p><strong>Date:</strong> {booking.booking_date}</p>
                {booking.booking_time && (
                  <p><strong>Time:</strong> {booking.booking_time}</p>
                )}
              </div>
              <span
                style={{
                  padding: '0.5rem 1rem',
                  borderRadius: '4px',
                  backgroundColor: booking.status === 'confirmed' ? '#27ae60' :
                    booking.status === 'completed' ? '#3498db' :
                    booking.status === 'cancelled' ? '#e74c3c' : '#95a5a6',
                  color: 'white'
                }}
              >
                {booking.status}
              </span>
            </div>

            {booking.product && (
              <div style={{ marginBottom: '1rem', padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
                <h4>Product</h4>
                <p><strong>Name:</strong> {booking.product.name}</p>
                <p><strong>Category:</strong> {booking.product.category}</p>
              </div>
            )}

            {booking.guide && (
              <div style={{ marginBottom: '1rem', padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
                <h4>Guide</h4>
                <p><strong>Name:</strong> {booking.guide.name}</p>
              </div>
            )}

            <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center' }}>
              <div>
                <p><strong>Total Amount:</strong> ₹{booking.total_amount}</p>
                <p><strong>Payment Status:</strong> {booking.payment_status}</p>
                {booking.blockchain_transaction_hash && (
                  <p style={{ fontSize: '0.875rem', color: '#666' }}>
                    <strong>Transaction Hash:</strong> {booking.blockchain_transaction_hash.substring(0, 30)}...
                  </p>
                )}
              </div>
              <p style={{ fontSize: '0.875rem', color: '#666' }}>
                Booked on: {new Date(booking.created_at).toLocaleDateString()}
              </p>
            </div>
          </div>
        ))
      )}
    </div>
  );
};

export default Bookings;
