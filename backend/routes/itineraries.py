from flask import Blueprint, request, jsonify
from models import db, Itinerary, ItineraryItem, Destination, User
from datetime import datetime
from services.ai_service import generate_itinerary

itineraries_bp = Blueprint('itineraries', __name__)

@itineraries_bp.route('/itineraries', methods=['GET'])
def get_itineraries():
    # Get user_id from query parameter (optional)
    user_id = request.args.get('user_id', type=int)
    if user_id:
        itineraries = Itinerary.query.filter_by(user_id=user_id).all()
    else:
        # Return all itineraries if no user_id specified
        itineraries = Itinerary.query.all()
    
    return jsonify({
        'itineraries': [itinerary_to_dict(it) for it in itineraries]
    }), 200

@itineraries_bp.route('/itineraries/<int:itinerary_id>', methods=['GET'])
def get_itinerary(itinerary_id):
    itinerary = Itinerary.query.get(itinerary_id)
    
    if not itinerary:
        return jsonify({'error': 'Itinerary not found'}), 404
    
    return jsonify(itinerary_to_dict(itinerary, include_items=True)), 200

@itineraries_bp.route('/itineraries/generate', methods=['POST'])
def generate_ai_itinerary():
    try:
        if not request.is_json:
            return jsonify({'error': 'Content-Type must be application/json'}), 400
        
        data = request.json
        if not data:
            return jsonify({'error': 'No JSON data provided'}), 400
        
        user_id = data.get('user_id')
        if not user_id:
            return jsonify({'error': 'user_id is required'}), 400
        
        # Validate required fields
        if not data.get('start_date'):
            return jsonify({'error': 'start_date is required'}), 400
        if not data.get('end_date'):
            return jsonify({'error': 'end_date is required'}), 400
        
        try:
            start_date = datetime.strptime(data.get('start_date'), '%Y-%m-%d').date()
            end_date = datetime.strptime(data.get('end_date'), '%Y-%m-%d').date()
        except ValueError as e:
            return jsonify({'error': f'Invalid date format. Use YYYY-MM-DD. Error: {str(e)}'}), 400
        
        if start_date > end_date:
            return jsonify({'error': 'start_date must be before or equal to end_date'}), 400
        
        preferences = data.get('preferences', {})
        
        # Use AI service to generate itinerary
        ai_itinerary = generate_itinerary(start_date, end_date, preferences)
        
        if not ai_itinerary or 'days' not in ai_itinerary:
            return jsonify({'error': 'Failed to generate itinerary. Please try again.'}), 500
        
        # Create itinerary in database
        itinerary = Itinerary(
            user_id=user_id,
            name=data.get('name', 'AI Generated Itinerary'),
            start_date=start_date,
            end_date=end_date,
            preferences=preferences,
            status='draft'
        )
        
        db.session.add(itinerary)
        db.session.flush()
        
        # Add itinerary items
        items_added = 0
        for day, items in enumerate(ai_itinerary.get('days', []), 1):
            for order, item in enumerate(items, 1):
                if not isinstance(item, dict) or 'destination_name' not in item:
                    continue
                
                destination = Destination.query.filter_by(name=item.get('destination_name')).first()
                if destination:
                    visit_time_str = item.get('visit_time')
                    visit_time = None
                    if visit_time_str:
                        try:
                            visit_time = datetime.strptime(visit_time_str, '%H:%M').time()
                        except (ValueError, TypeError):
                            pass
                    
                    itinerary_item = ItineraryItem(
                        itinerary_id=itinerary.id,
                        destination_id=destination.id,
                        day=day,
                        order=order,
                        visit_time=visit_time,
                        notes=item.get('notes')
                    )
                    db.session.add(itinerary_item)
                    items_added += 1
        
        if items_added == 0:
            # If no items were added, still commit the itinerary but log a warning
            print(f"Warning: No itinerary items were added for itinerary {itinerary.id}")
        
        db.session.commit()
        
        return jsonify(itinerary_to_dict(itinerary, include_items=True)), 201
    
    except Exception as e:
        db.session.rollback()
        print(f"Error generating itinerary: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Failed to generate itinerary: {str(e)}'}), 500

@itineraries_bp.route('/itineraries', methods=['POST'])
def create_itinerary():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    
    itinerary = Itinerary(
        user_id=user_id,
        name=data.get('name'),
        start_date=datetime.strptime(data.get('start_date'), '%Y-%m-%d').date(),
        end_date=datetime.strptime(data.get('end_date'), '%Y-%m-%d').date(),
        preferences=data.get('preferences', {}),
        status='draft'
    )
    
    db.session.add(itinerary)
    db.session.commit()
    
    return jsonify(itinerary_to_dict(itinerary)), 201

@itineraries_bp.route('/itineraries/<int:itinerary_id>/items', methods=['POST'])
def add_itinerary_item(itinerary_id):
    itinerary = Itinerary.query.get(itinerary_id)
    
    if not itinerary:
        return jsonify({'error': 'Itinerary not found'}), 404
    
    data = request.json
    
    item = ItineraryItem(
        itinerary_id=itinerary_id,
        destination_id=data.get('destination_id'),
        day=data.get('day'),
        order=data.get('order'),
        visit_time=datetime.strptime(data.get('visit_time'), '%H:%M').time() if data.get('visit_time') else None,
        notes=data.get('notes')
    )
    
    db.session.add(item)
    db.session.commit()
    
    return jsonify(item_to_dict(item)), 201

@itineraries_bp.route('/itineraries/<int:itinerary_id>', methods=['PUT'])
def update_itinerary(itinerary_id):
    itinerary = Itinerary.query.get(itinerary_id)
    
    if not itinerary:
        return jsonify({'error': 'Itinerary not found'}), 404
    
    data = request.json
    
    if 'name' in data:
        itinerary.name = data['name']
    if 'status' in data:
        itinerary.status = data['status']
    if 'preferences' in data:
        itinerary.preferences = data['preferences']
    
    db.session.commit()
    
    return jsonify(itinerary_to_dict(itinerary, include_items=True)), 200

def itinerary_to_dict(itinerary, include_items=False):
    result = {
        'id': itinerary.id,
        'name': itinerary.name,
        'start_date': itinerary.start_date.isoformat(),
        'end_date': itinerary.end_date.isoformat(),
        'preferences': itinerary.preferences,
        'status': itinerary.status,
        'created_at': itinerary.created_at.isoformat()
    }
    
    if include_items:
        items = ItineraryItem.query.filter_by(itinerary_id=itinerary.id).order_by(
            ItineraryItem.day, ItineraryItem.order
        ).all()
        result['items'] = [item_to_dict(item) for item in items]
    
    return result

def item_to_dict(item):
    dest_dict = dest_to_dict(item.destination) if item.destination else None
    return {
        'id': item.id,
        'destination': dest_dict,
        'day': item.day,
        'order': item.order,
        'visit_time': item.visit_time.strftime('%H:%M') if item.visit_time else None,
        'notes': item.notes
    }

def dest_to_dict(dest):
    return {
        'id': dest.id,
        'name': dest.name,
        'description': dest.description,
        'category': dest.category,
        'latitude': dest.latitude,
        'longitude': dest.longitude,
        'images': dest.images or []
    }
