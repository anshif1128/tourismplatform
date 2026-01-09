from flask import Blueprint, request, jsonify
from models import db, Guide, User, Review
from services.blockchain_service import blockchain_service

guides_bp = Blueprint('guides', __name__)

@guides_bp.route('/guides', methods=['GET'])
def get_guides():
    language = request.args.get('language')
    specialization = request.args.get('specialization')
    min_rating = request.args.get('min_rating', type=float)
    verified_only = request.args.get('verified_only', 'false').lower() == 'true'
    
    query = Guide.query
    
    if language:
        query = query.filter(Guide.languages.contains([language]))
    
    if specialization:
        query = query.filter(Guide.specializations.contains([specialization]))
    
    if min_rating:
        query = query.filter(Guide.rating >= min_rating)
    
    if verified_only:
        query = query.filter(Guide.verification_status == 'verified')
    
    guides = query.all()
    
    return jsonify({
        'guides': [guide_to_dict(g) for g in guides]
    }), 200

@guides_bp.route('/guides/<int:guide_id>', methods=['GET'])
def get_guide(guide_id):
    guide = Guide.query.get(guide_id)
    
    if not guide:
        return jsonify({'error': 'Guide not found'}), 404
    
    return jsonify(guide_to_dict(guide, include_details=True)), 200

@guides_bp.route('/guides', methods=['POST'])
def create_guide():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    data = request.json
    
    # Check if user already has a guide profile
    existing = Guide.query.filter_by(user_id=user_id).first()
    if existing:
        return jsonify({'error': 'Guide profile already exists'}), 400
    
    guide = Guide(
        user_id=user_id,
        name=data.get('name'),
        languages=data.get('languages', []),
        specializations=data.get('specializations', []),
        hourly_rate=data.get('hourly_rate'),
        bio=data.get('bio'),
        contact_info=data.get('contact_info', {}),
        availability=data.get('availability', {})
    )
    
    db.session.add(guide)
    db.session.commit()
    
    return jsonify(guide_to_dict(guide)), 201

@guides_bp.route('/guides/<int:guide_id>/verify', methods=['POST'])
def verify_guide(guide_id):
    # Admin-only in production
    guide = Guide.query.get(guide_id)
    
    if not guide:
        return jsonify({'error': 'Guide not found'}), 404
    
    # Create blockchain certificate
    cert_hash = blockchain_service.verify_guide(guide_id, {
        'name': guide.name,
        'user_id': guide.user_id
    })
    
    guide.verification_status = 'verified'
    guide.blockchain_certificate_hash = cert_hash
    
    db.session.commit()
    
    return jsonify({
        'message': 'Guide verified successfully',
        'certificate_hash': cert_hash,
        'guide': guide_to_dict(guide)
    }), 200

def guide_to_dict(guide, include_details=False):
    result = {
        'id': guide.id,
        'name': guide.name,
        'languages': guide.languages or [],
        'specializations': guide.specializations or [],
        'hourly_rate': guide.hourly_rate,
        'rating': guide.rating,
        'verification_status': guide.verification_status,
        'blockchain_certificate_hash': guide.blockchain_certificate_hash
    }
    
    if include_details:
        result.update({
            'bio': guide.bio,
            'contact_info': guide.contact_info,
            'availability': guide.availability
        })
    
    return result
