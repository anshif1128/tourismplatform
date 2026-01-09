from flask import Blueprint, request, jsonify
from models import db, User
from datetime import datetime

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/register', methods=['POST'])
def register():
    try:
        # Check if request has JSON data
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        username = data.get('username')
        email = data.get('email')
        password = data.get('password')
        role = data.get('role', 'tourist')
        
        # Validate required fields
        if not username or not email or not password:
            return jsonify({'error': 'Missing required fields: username, email, and password are required'}), 400
        
        # Validate username and email format
        if not isinstance(username, str) or len(username.strip()) == 0:
            return jsonify({'error': 'Username must be a non-empty string'}), 400
        
        if not isinstance(email, str) or '@' not in email:
            return jsonify({'error': 'Invalid email format'}), 400
        
        if not isinstance(password, str) or len(password) < 6:
            return jsonify({'error': 'Password must be at least 6 characters long'}), 400
        
        # Check for existing username or email
        if User.query.filter_by(username=username).first():
            return jsonify({'error': 'Username already exists'}), 400
        
        if User.query.filter_by(email=email).first():
            return jsonify({'error': 'Email already exists'}), 400
        
        # Validate role
        valid_roles = ['tourist', 'guide', 'vendor', 'admin']
        if role not in valid_roles:
            role = 'tourist'
        
        # Create new user
        user = User(username=username.strip(), email=email.strip().lower(), role=role)
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        # Return user data (no token needed)
        return jsonify({
            'message': 'User created successfully',
            'user': user.to_dict()
        }), 201
        
    except Exception as e:
        db.session.rollback()
        print(f"Registration error: {str(e)}")
        return jsonify({'error': f'Registration failed: {str(e)}'}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    try:
        # Check if request has JSON data
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        
        data = request.get_json()
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        username = data.get('username')
        password = data.get('password')
        
        if not username or not password:
            return jsonify({'error': 'Missing username or password'}), 400
        
        user = User.query.filter_by(username=username).first()
        
        if not user or not user.check_password(password):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        # Return user data (no token needed)
        return jsonify({
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        print(f"Login error: {str(e)}")
        return jsonify({'error': f'Login failed: {str(e)}'}), 500

@auth_bp.route('/profile', methods=['GET'])
def get_profile():
    # Get user_id from query parameter or request data
    user_id = request.args.get('user_id') or (request.json.get('user_id') if request.is_json else None)
    
    if not user_id:
        return jsonify({'error': 'user_id is required'}), 400
    
    try:
        user_id = int(user_id)
    except (ValueError, TypeError):
        return jsonify({'error': 'Invalid user_id'}), 400
    
    user = User.query.get(user_id)
    
    if not user:
        return jsonify({'error': 'User not found'}), 404
    
    return jsonify(user.to_dict()), 200
