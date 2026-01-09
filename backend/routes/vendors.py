from flask import Blueprint, request, jsonify
from models import db, Vendor, User
from services.blockchain_service import blockchain_service

vendors_bp = Blueprint('vendors', __name__)

@vendors_bp.route('/vendors', methods=['GET'])
def get_vendors():
    business_type = request.args.get('business_type')
    verified_only = request.args.get('verified_only', 'false').lower() == 'true'
    
    query = Vendor.query
    
    if business_type:
        query = query.filter(Vendor.business_type == business_type)
    
    if verified_only:
        query = query.filter(Vendor.verification_status == 'verified')
    
    vendors = query.all()
    
    return jsonify({
        'vendors': [vendor_to_dict(v) for v in vendors]
    }), 200

@vendors_bp.route('/vendors/<int:vendor_id>', methods=['GET'])
def get_vendor(vendor_id):
    vendor = Vendor.query.get(vendor_id)
    
    if not vendor:
        return jsonify({'error': 'Vendor not found'}), 404
    
    return jsonify(vendor_to_dict(vendor, include_products=True)), 200

@vendors_bp.route('/vendors', methods=['POST'])
def create_vendor():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    data = request.json
    
    existing = Vendor.query.filter_by(user_id=user_id).first()
    if existing:
        return jsonify({'error': 'Vendor profile already exists'}), 400
    
    vendor = Vendor(
        user_id=user_id,
        business_name=data.get('business_name'),
        business_type=data.get('business_type'),
        description=data.get('description'),
        location=data.get('location', {}),
        contact_info=data.get('contact_info', {})
    )
    
    db.session.add(vendor)
    db.session.commit()
    
    return jsonify(vendor_to_dict(vendor)), 201

@vendors_bp.route('/vendors/<int:vendor_id>/verify', methods=['POST'])
def verify_vendor(vendor_id):
    vendor = Vendor.query.get(vendor_id)
    
    if not vendor:
        return jsonify({'error': 'Vendor not found'}), 404
    
    cert_hash = blockchain_service.verify_vendor(vendor_id, {
        'business_name': vendor.business_name,
        'user_id': vendor.user_id
    })
    
    vendor.verification_status = 'verified'
    vendor.blockchain_certificate_hash = cert_hash
    
    db.session.commit()
    
    return jsonify({
        'message': 'Vendor verified successfully',
        'certificate_hash': cert_hash,
        'vendor': vendor_to_dict(vendor)
    }), 200

def vendor_to_dict(vendor, include_products=False):
    result = {
        'id': vendor.id,
        'business_name': vendor.business_name,
        'business_type': vendor.business_type,
        'description': vendor.description,
        'location': vendor.location or {},
        'rating': vendor.rating,
        'verification_status': vendor.verification_status,
        'blockchain_certificate_hash': vendor.blockchain_certificate_hash
    }
    
    if include_products:
        result['products'] = [product_to_dict(p) for p in vendor.products if p.is_active]
    
    return result

def product_to_dict(product):
    return {
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'category': product.category,
        'price': product.price,
        'images': product.images or []
    }
