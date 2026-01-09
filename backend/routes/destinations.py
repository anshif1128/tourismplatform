from flask import Blueprint, request, jsonify
from models import db, Destination, Review
from sqlalchemy import func

destinations_bp = Blueprint('destinations', __name__)

@destinations_bp.route('/destinations', methods=['GET'])
def get_destinations():
    category = request.args.get('category')
    search = request.args.get('search')
    page = request.args.get('page', 1, type=int)
    per_page = request.args.get('per_page', 20, type=int)
    
    query = Destination.query
    
    if category:
        query = query.filter(Destination.category == category)
    
    if search:
        query = query.filter(
            (Destination.name.ilike(f'%{search}%')) |
            (Destination.description.ilike(f'%{search}%'))
        )
    
    destinations = query.paginate(page=page, per_page=per_page, error_out=False)
    
    return jsonify({
        'destinations': [dest_to_dict(d) for d in destinations.items],
        'total': destinations.total,
        'page': page,
        'per_page': per_page
    }), 200

@destinations_bp.route('/destinations/<int:dest_id>', methods=['GET'])
def get_destination(dest_id):
    destination = Destination.query.get(dest_id)
    
    if not destination:
        return jsonify({'error': 'Destination not found'}), 404
    
    # Increment visit count
    destination.visit_count += 1
    db.session.commit()
    
    return jsonify(dest_to_dict(destination)), 200

@destinations_bp.route('/destinations', methods=['POST'])
def create_destination():
    data = request.json
    
    destination = Destination(
        name=data.get('name'),
        description=data.get('description'),
        category=data.get('category'),
        latitude=data.get('latitude'),
        longitude=data.get('longitude'),
        address=data.get('address'),
        images=data.get('images', []),
        ar_vr_url=data.get('ar_vr_url'),
        opening_hours=data.get('opening_hours'),
        entry_fee=data.get('entry_fee', 0)
    )
    
    db.session.add(destination)
    db.session.commit()
    
    return jsonify(dest_to_dict(destination)), 201

@destinations_bp.route('/destinations/<int:dest_id>/nearby', methods=['GET'])
def get_nearby_destinations(dest_id):
    destination = Destination.query.get(dest_id)
    
    if not destination:
        return jsonify({'error': 'Destination not found'}), 404
    
    radius = request.args.get('radius', 50, type=float)  # km
    
    # Simple distance calculation (for production, use proper geospatial queries)
    nearby = Destination.query.filter(Destination.id != dest_id).all()
    nearby_with_distance = []
    
    for dest in nearby:
        distance = calculate_distance(
            destination.latitude, destination.longitude,
            dest.latitude, dest.longitude
        )
        if distance <= radius:
            nearby_with_distance.append({
                **dest_to_dict(dest),
                'distance_km': round(distance, 2)
            })
    
    return jsonify({'nearby_destinations': nearby_with_distance}), 200

def dest_to_dict(dest):
    return {
        'id': dest.id,
        'name': dest.name,
        'description': dest.description,
        'category': dest.category,
        'latitude': dest.latitude,
        'longitude': dest.longitude,
        'address': dest.address,
        'images': dest.images or [],
        'ar_vr_url': dest.ar_vr_url,
        'opening_hours': dest.opening_hours,
        'entry_fee': dest.entry_fee,
        'rating': dest.rating,
        'visit_count': dest.visit_count
    }

def calculate_distance(lat1, lon1, lat2, lon2):
    from math import radians, cos, sin, asin, sqrt
    R = 6371  # Earth radius in km
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    return 2 * asin(sqrt(a)) * R
