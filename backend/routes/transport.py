from flask import Blueprint, request, jsonify
from models import db, Transport
from geopy.distance import geodesic

transport_bp = Blueprint('transport', __name__)

@transport_bp.route('/transport', methods=['GET'])
def get_transport():
    transport_type = request.args.get('type')
    latitude = request.args.get('latitude', type=float)
    longitude = request.args.get('longitude', type=float)
    radius = request.args.get('radius', 10, type=float)  # km
    
    query = Transport.query.filter_by(status='active')
    
    if transport_type:
        query = query.filter(Transport.transport_type == transport_type)
    
    transports = query.all()
    
    # Filter by proximity if coordinates provided
    if latitude and longitude:
        nearby_transports = []
        for transport in transports:
            if transport.current_location:
                distance = geodesic(
                    (latitude, longitude),
                    (transport.current_location.get('latitude'), transport.current_location.get('longitude'))
                ).kilometers
                if distance <= radius:
                    nearby_transports.append({
                        **transport_to_dict(transport),
                        'distance_km': round(distance, 2)
                    })
        return jsonify({'transports': nearby_transports}), 200
    
    return jsonify({
        'transports': [transport_to_dict(t) for t in transports]
    }), 200

@transport_bp.route('/transport/<int:transport_id>', methods=['GET'])
def get_transport_details(transport_id):
    transport = Transport.query.get(transport_id)
    
    if not transport:
        return jsonify({'error': 'Transport not found'}), 404
    
    return jsonify(transport_to_dict(transport, include_details=True)), 200

@transport_bp.route('/transport/route', methods=['POST'])
def get_route():
    """Get route between two points"""
    data = request.json
    from_lat = data.get('from_latitude')
    from_lon = data.get('from_longitude')
    to_lat = data.get('to_latitude')
    to_lon = data.get('to_longitude')
    
    if not all([from_lat, from_lon, to_lat, to_lon]):
        return jsonify({'error': 'Missing coordinates'}), 400
    
    # Calculate distance
    distance_km = geodesic((from_lat, from_lon), (to_lat, to_lon)).kilometers
    
    # In production, integrate with Google Maps API or similar
    route_info = {
        'from': {'latitude': from_lat, 'longitude': from_lon},
        'to': {'latitude': to_lat, 'longitude': to_lon},
        'distance_km': round(distance_km, 2),
        'estimated_time_minutes': round(distance_km * 2),  # Rough estimate
        'suggested_transport': get_suggested_transport(distance_km)
    }
    
    return jsonify(route_info), 200

def get_suggested_transport(distance_km):
    """Suggest transport type based on distance"""
    if distance_km < 5:
        return 'auto'
    elif distance_km < 50:
        return 'taxi'
    elif distance_km < 200:
        return 'bus'
    else:
        return 'train'

def transport_to_dict(transport, include_details=False):
    result = {
        'id': transport.id,
        'name': transport.name,
        'transport_type': transport.transport_type,
        'fare': transport.fare,
        'current_location': transport.current_location
    }
    
    if include_details:
        result.update({
            'route': transport.route,
            'schedule': transport.schedule
        })
    
    return result
