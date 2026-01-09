from flask import Blueprint, request, jsonify
from models import db, Review, Destination, Guide, Vendor
from services.ai_service import analyze_sentiment

reviews_bp = Blueprint('reviews', __name__)

@reviews_bp.route('/reviews', methods=['GET'])
def get_reviews():
    destination_id = request.args.get('destination_id', type=int)
    guide_id = request.args.get('guide_id', type=int)
    vendor_id = request.args.get('vendor_id', type=int)
    
    query = Review.query
    
    if destination_id:
        query = query.filter(Review.destination_id == destination_id)
    if guide_id:
        query = query.filter(Review.guide_id == guide_id)
    if vendor_id:
        query = query.filter(Review.vendor_id == vendor_id)
    
    reviews = query.order_by(Review.created_at.desc()).limit(50).all()
    
    return jsonify({
        'reviews': [review_to_dict(r) for r in reviews]
    }), 200

@reviews_bp.route('/reviews', methods=['POST'])
def create_review():
    data = request.json
    user_id = data.get('user_id', 1)  # Default to user_id=1 if not provided
    data = request.json
    
    # Analyze sentiment
    comment = data.get('comment', '')
    sentiment_score = analyze_sentiment(comment) if comment else 0.0
    
    review = Review(
        user_id=user_id,
        destination_id=data.get('destination_id'),
        guide_id=data.get('guide_id'),
        vendor_id=data.get('vendor_id'),
        rating=data.get('rating'),
        comment=comment,
        sentiment_score=sentiment_score
    )
    
    db.session.add(review)
    db.session.flush()
    
    # Update ratings
    update_rating(data.get('destination_id'), data.get('guide_id'), data.get('vendor_id'))
    
    db.session.commit()
    
    return jsonify(review_to_dict(review)), 201

def update_rating(destination_id=None, guide_id=None, vendor_id=None):
    """Update average rating after new review"""
    if destination_id:
        destination = Destination.query.get(destination_id)
        if destination:
            avg_rating = db.session.query(db.func.avg(Review.rating)).filter_by(
                destination_id=destination_id
            ).scalar()
            destination.rating = round(avg_rating or 0, 2)
    
    if guide_id:
        guide = Guide.query.get(guide_id)
        if guide:
            avg_rating = db.session.query(db.func.avg(Review.rating)).filter_by(
                guide_id=guide_id
            ).scalar()
            guide.rating = round(avg_rating or 0, 2)
    
    if vendor_id:
        vendor = Vendor.query.get(vendor_id)
        if vendor:
            avg_rating = db.session.query(db.func.avg(Review.rating)).filter_by(
                vendor_id=vendor_id
            ).scalar()
            vendor.rating = round(avg_rating or 0, 2)

def review_to_dict(review):
    return {
        'id': review.id,
        'user': {
            'id': review.user.id,
            'username': review.user.username
        },
        'destination_id': review.destination_id,
        'guide_id': review.guide_id,
        'vendor_id': review.vendor_id,
        'rating': review.rating,
        'comment': review.comment,
        'sentiment_score': review.sentiment_score,
        'created_at': review.created_at.isoformat()
    }
