import React, { createContext, useState, useContext, useEffect, useCallback, useMemo } from 'react';
import axios from 'axios';

// Configure axios defaults
axios.defaults.baseURL = process.env.REACT_APP_API_URL || '';
axios.defaults.headers.common['Content-Type'] = 'application/json';

// No JWT interceptors needed - authentication removed

const AuthContext = createContext();

export const useAuth = () => {
  const context = useContext(AuthContext);
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider');
  }
  return context;
};

export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [token, setToken] = useState(localStorage.getItem('token'));
  const [loading, setLoading] = useState(true);

  const logout = useCallback(() => {
    setToken(null);
    setUser(null);
  }, []);

  const fetchUserProfile = useCallback(async (userId) => {
    try {
      const response = await axios.get(`/api/auth/profile?user_id=${userId}`);
      setUser(response.data);
      setLoading(false);
    } catch (error) {
      console.error('Failed to fetch user profile:', error);
      setLoading(false);
    }
  }, []);

  // Initialize auth state on mount
  useEffect(() => {
    // No token-based auth, just set loading to false
    setLoading(false);
  }, []);

  const login = useCallback(async (username, password) => {
    try {
      const response = await axios.post('/api/auth/login', {
        username,
        password
      });
      
      // Validate response structure
      if (!response.data || !response.data.user) {
        console.error('Invalid login response:', response.data);
        return {
          success: false,
          error: 'Invalid response from server'
        };
      }
      
      const { user: userData } = response.data;
      
      // Update state atomically (no token needed)
      setToken(null);  // No token
      setUser(userData);
      setLoading(false);
      
      console.log('Login successful, user:', userData);
      
      return { success: true };
    } catch (error) {
      console.error('Login error:', error);
      console.error('Error response:', error.response);
      
      let errorMessage = 'Login failed';
      
      if (error.response) {
        errorMessage = error.response.data?.error || 
                       error.response.data?.message || 
                       `Server error: ${error.response.status}`;
      } else if (error.request) {
        errorMessage = 'Cannot connect to server. Please check if the backend is running on http://localhost:5000';
      } else {
        errorMessage = error.message || 'An unexpected error occurred';
      }
      
      return {
        success: false,
        error: errorMessage
      };
    }
  }, []);

  const register = useCallback(async (username, email, password, role = 'tourist') => {
    try {
      const response = await axios.post('/api/auth/register', {
        username,
        email,
        password,
        role
      });
      const { user: userData } = response.data;
      
      // Update state atomically (no token needed)
      setToken(null);  // No token
      setUser(userData);
      setLoading(false);
      
      return { success: true };
    } catch (error) {
      console.error('Registration error:', error);
      console.error('Error response:', error.response);
      
      // Better error message handling
      let errorMessage = 'Registration failed';
      
      if (error.response) {
        // Server responded with error status
        errorMessage = error.response.data?.error || 
                       error.response.data?.message || 
                       `Server error: ${error.response.status} ${error.response.statusText}`;
      } else if (error.request) {
        // Request made but no response received
        errorMessage = 'Cannot connect to server. Please check if the backend is running on http://localhost:5000';
      } else {
        // Error in request setup
        errorMessage = error.message || 'An unexpected error occurred';
      }
      
      return {
        success: false,
        error: errorMessage
      };
    }
  }, []);

  const value = useMemo(() => ({
    user,
    token,
    loading,
    login,
    register,
    logout,
    isAuthenticated: !!user  // Authenticated if user exists
  }), [user, token, loading, login, register, logout]);

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>;
};
