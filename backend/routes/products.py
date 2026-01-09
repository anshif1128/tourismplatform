from flask import Blueprint, request, jsonify
from models import db, Product, Vendor

products_bp = Blueprint('products', __name__)

@products_bp.route('/products', methods=['GET'])
def get_products():
    category = request.args.get('category')
    vendor_id = request.args.get('vendor_id', type=int)
    min_price = request.args.get('min_price', type=float)
    max_price = request.args.get('max_price', type=float)
    search = request.args.get('search')
    
    query = Product.query.filter_by(is_active=True)
    
    if category:
        query = query.filter(Product.category == category)
    
    if vendor_id:
        query = query.filter(Product.vendor_id == vendor_id)
    
    if min_price:
        query = query.filter(Product.price >= min_price)
    
    if max_price:
        query = query.filter(Product.price <= max_price)
    
    if search:
        query = query.filter(
            (Product.name.ilike(f'%{search}%')) |
            (Product.description.ilike(f'%{search}%'))
        )
    
    products = query.all()
    
    return jsonify({
        'products': [product_to_dict(p) for p in products]
    }), 200

@products_bp.route('/products/<int:product_id>', methods=['GET'])
def get_product(product_id):
    product = Product.query.get(product_id)
    
    if not product or not product.is_active:
        return jsonify({'error': 'Product not found'}), 404
    
    return jsonify(product_to_dict(product, include_vendor=True)), 200

@products_bp.route('/products', methods=['POST'])
def create_product():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    
    vendor = Vendor.query.filter_by(user_id=user_id).first()
    if not vendor:
        return jsonify({'error': 'Vendor profile required'}), 403
    
    product = Product(
        vendor_id=vendor.id,
        name=data.get('name'),
        description=data.get('description'),
        category=data.get('category'),
        price=data.get('price'),
        images=data.get('images', []),
        stock=data.get('stock', 0)
    )
    
    db.session.add(product)
    db.session.commit()
    
    return jsonify(product_to_dict(product)), 201

def product_to_dict(product, include_vendor=False):
    result = {
        'id': product.id,
        'name': product.name,
        'description': product.description,
        'category': product.category,
        'price': product.price,
        'images': product.images or [],
        'stock': product.stock
    }
    
    if include_vendor:
        result['vendor'] = {
            'id': product.vendor.id,
            'business_name': product.vendor.business_name,
            'rating': product.vendor.rating
        }
    
    return result
