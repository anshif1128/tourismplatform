from flask import Blueprint, request, jsonify
from models import db, Booking, Product, Guide, User
from services.blockchain_service import blockchain_service
from datetime import datetime

bookings_bp = Blueprint('bookings', __name__)

@bookings_bp.route('/bookings', methods=['GET'])
def get_bookings():
    user_id = request.args.get('user_id', type=int)
    if user_id:
        bookings = Booking.query.filter_by(user_id=user_id).all()
    else:
        bookings = Booking.query.all()
    
    return jsonify({
        'bookings': [booking_to_dict(b) for b in bookings]
    }), 200

@bookings_bp.route('/bookings/<int:booking_id>', methods=['GET'])
def get_booking(booking_id):
    booking = Booking.query.get(booking_id)
    
    if not booking:
        return jsonify({'error': 'Booking not found'}), 404
    
    return jsonify(booking_to_dict(booking)), 200

@bookings_bp.route('/bookings', methods=['POST'])
def create_booking():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    data = request.json
    
    booking = Booking(
        user_id=user_id,
        product_id=data.get('product_id'),
        guide_id=data.get('guide_id'),
        booking_type=data.get('booking_type'),
        booking_date=datetime.strptime(data.get('booking_date'), '%Y-%m-%d').date(),
        booking_time=datetime.strptime(data.get('booking_time'), '%H:%M').time() if data.get('booking_time') else None,
        quantity=data.get('quantity', 1),
        total_amount=data.get('total_amount'),
        status='pending'
    )
    
    db.session.add(booking)
    db.session.flush()
    
    # Create blockchain transaction
    user = User.query.get(user_id)
    if booking.product:
        vendor = booking.product.vendor
        to_address = vendor.blockchain_address or 'vendor_address'
    elif booking.guide:
        guide = Guide.query.get(booking.guide_id)
        to_address = guide.blockchain_address or 'guide_address'
    else:
        to_address = 'platform_address'
    
    tx_hash = blockchain_service.create_transaction(
        booking.id,
        booking.total_amount,
        user.blockchain_address or 'user_address',
        to_address
    )
    
    booking.blockchain_transaction_hash = tx_hash
    booking.payment_status = 'confirmed'
    booking.status = 'confirmed'
    
    db.session.commit()
    
    return jsonify(booking_to_dict(booking)), 201

def booking_to_dict(booking):
    result = {
        'id': booking.id,
        'booking_type': booking.booking_type,
        'booking_date': booking.booking_date.isoformat(),
        'booking_time': booking.booking_time.strftime('%H:%M') if booking.booking_time else None,
        'quantity': booking.quantity,
        'total_amount': booking.total_amount,
        'status': booking.status,
        'payment_status': booking.payment_status,
        'blockchain_transaction_hash': booking.blockchain_transaction_hash,
        'created_at': booking.created_at.isoformat()
    }
    
    if booking.product:
        result['product'] = {
            'id': booking.product.id,
            'name': booking.product.name,
            'category': booking.product.category
        }
    
    if booking.guide:
        result['guide'] = {
            'id': booking.guide.id,
            'name': booking.guide.name
        }
    
    return result
