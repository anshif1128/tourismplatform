import React, { useState, useEffect } from 'react';
import axios from 'axios';
import { useAuth } from '../context/AuthContext';
import {
  BarChart,
  Bar,
  LineChart,
  Line,
  PieChart,
  Pie,
  Cell,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  ResponsiveContainer
} from 'recharts';

const Analytics = () => {
  const { user } = useAuth();
  const [dashboardData, setDashboardData] = useState(null);
  const [trends, setTrends] = useState(null);
  const [loading, setLoading] = useState(true);
  const [days, setDays] = useState(30);

  useEffect(() => {
    if (user?.role === 'admin') {
      fetchDashboard();
      fetchTrends();
    }
  }, [user, days]);

  const fetchDashboard = async () => {
    try {
      const response = await axios.get('/api/analytics/dashboard', {
        params: { days }
      });
      setDashboardData(response.data);
    } catch (error) {
      console.error('Failed to fetch dashboard:', error);
    } finally {
      setLoading(false);
    }
  };

  const fetchTrends = async () => {
    try {
      const response = await axios.get('/api/analytics/trends', {
        params: { metric_type: 'bookings', days }
      });
      setTrends(response.data.trends || []);
    } catch (error) {
      console.error('Failed to fetch trends:', error);
    }
  };

  if (user?.role !== 'admin') {
    return (
      <div className="container">
        <div className="card">
          <h2>Access Denied</h2>
          <p>You must be an admin to access the analytics dashboard.</p>
        </div>
      </div>
    );
  }

  if (loading || !dashboardData) {
    return (
      <div className="container">
        <div className="spinner"></div>
      </div>
    );
  }

  const COLORS = ['#667eea', '#764ba2', '#f093fb', '#4facfe', '#00f2fe'];

  return (
    <div className="container">
      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '2rem' }}>
        <h1>Analytics Dashboard</h1>
        <select
          className="form-control"
          style={{ width: '200px' }}
          value={days}
          onChange={(e) => setDays(parseInt(e.target.value))}
        >
          <option value={7}>Last 7 days</option>
          <option value={30}>Last 30 days</option>
          <option value={90}>Last 90 days</option>
        </select>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-4" style={{ marginBottom: '2rem' }}>
        <div className="card">
          <h3 style={{ color: '#667eea', fontSize: '2rem' }}>{dashboardData.visitors.total}</h3>
          <p>Total Visitors</p>
        </div>
        <div className="card">
          <h3 style={{ color: '#27ae60', fontSize: '2rem' }}>{dashboardData.bookings.total}</h3>
          <p>Total Bookings</p>
        </div>
        <div className="card">
          <h3 style={{ color: '#3498db', fontSize: '2rem' }}>₹{dashboardData.bookings.revenue.toLocaleString()}</h3>
          <p>Total Revenue</p>
        </div>
        <div className="card">
          <h3 style={{ color: '#e74c3c', fontSize: '2rem' }}>
            {dashboardData.sentiment.average_score > 0 ? '😊' : dashboardData.sentiment.average_score < 0 ? '😞' : '😐'}
          </h3>
          <p>Avg Sentiment</p>
        </div>
      </div>

      {/* Trends Chart */}
      {trends && trends.length > 0 && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h3>Booking Trends</h3>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={trends}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="date" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="value" stroke="#667eea" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}

      {/* Top Destinations */}
      {dashboardData.destinations.top_visited && dashboardData.destinations.top_visited.length > 0 && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h3>Top Visited Destinations</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={dashboardData.destinations.top_visited.slice(0, 10)}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
              <YAxis />
              <Tooltip />
              <Bar dataKey="visits" fill="#667eea" />
            </BarChart>
          </ResponsiveContainer>
        </div>
      )}

      {/* Category Distribution */}
      {dashboardData.categories.popular && dashboardData.categories.popular.length > 0 && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h3>Category Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={dashboardData.categories.popular}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ category, percent }) => `${category}: ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="count"
              >
                {dashboardData.categories.popular.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      )}

      {/* Guide Performance */}
      {dashboardData.guides.top_performers && dashboardData.guides.top_performers.length > 0 && (
        <div className="card" style={{ marginBottom: '2rem' }}>
          <h3>Top Performing Guides</h3>
          <div className="grid grid-2">
            {dashboardData.guides.top_performers.slice(0, 10).map((guide) => (
              <div key={guide.name} style={{ padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
                <h4>{guide.name}</h4>
                <p>⭐ Rating: {guide.rating}</p>
                <p>Bookings: {guide.booking_count}</p>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Vendor Performance */}
      {dashboardData.vendors.top_performers && dashboardData.vendors.top_performers.length > 0 && (
        <div className="card">
          <h3>Top Performing Vendors</h3>
          <div className="grid grid-2">
            {dashboardData.vendors.top_performers.slice(0, 10).map((vendor) => (
              <div key={vendor.business_name} style={{ padding: '1rem', backgroundColor: '#f8f9fa', borderRadius: '4px' }}>
                <h4>{vendor.business_name}</h4>
                <p>Type: {vendor.business_type}</p>
                <p>⭐ Rating: {vendor.rating}</p>
                <p>Products: {vendor.product_count}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};

export default Analytics;
