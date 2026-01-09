from flask import Blueprint, request, jsonify
from models import db, Analytics, Destination, Booking, Review, User, Guide, Vendor, Product
from datetime import datetime, timedelta
from sqlalchemy import func

analytics_bp = Blueprint('analytics', __name__)

@analytics_bp.route('/analytics/dashboard', methods=['GET'])
def get_dashboard():
    """Get comprehensive analytics dashboard for tourism officials"""
    
    # Date range (last 30 days by default)
    days = request.args.get('days', 30, type=int)
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)
    
    # Total visitors
    total_visitors = User.query.filter(
        User.created_at >= start_date,
        User.role == 'tourist'
    ).count()
    
    # Destination visits
    destination_visits = db.session.query(
        Destination.name,
        func.sum(Destination.visit_count).label('visits')
    ).filter(
        Destination.visit_count > 0
    ).group_by(Destination.id, Destination.name).order_by(
        func.sum(Destination.visit_count).desc()
    ).limit(10).all()
    
    # Bookings statistics
    total_bookings = Booking.query.filter(Booking.created_at >= start_date).count()
    confirmed_bookings = Booking.query.filter(
        Booking.created_at >= start_date,
        Booking.status == 'confirmed'
    ).count()
    total_revenue = db.session.query(func.sum(Booking.total_amount)).filter(
        Booking.created_at >= start_date,
        Booking.status.in_(['confirmed', 'completed'])
    ).scalar() or 0
    
    # Review sentiment
    avg_sentiment = db.session.query(func.avg(Review.sentiment_score)).filter(
        Review.created_at >= start_date
    ).scalar() or 0
    
    # Popular categories
    popular_categories = db.session.query(
        Destination.category,
        func.count(Destination.id).label('count')
    ).filter(Destination.category.isnot(None)).group_by(
        Destination.category
    ).all()
    
    # Guide performance
    guide_performance = db.session.query(
        Guide.name,
        Guide.rating,
        func.count(Booking.id).label('booking_count')
    ).outerjoin(Booking, Guide.id == Booking.guide_id).filter(
        Booking.created_at >= start_date if Booking.created_at else True
    ).group_by(Guide.id, Guide.name, Guide.rating).order_by(
        Guide.rating.desc()
    ).limit(10).all()
    
    # Vendor performance
    vendor_performance = db.session.query(
        Vendor.business_name,
        Vendor.business_type,
        Vendor.rating,
        func.count(Product.id).label('product_count')
    ).join(Product, Vendor.id == Product.vendor_id).group_by(
        Vendor.id, Vendor.business_name, Vendor.business_type, Vendor.rating
    ).order_by(Vendor.rating.desc()).limit(10).all()
    
    return jsonify({
        'period': {
            'start_date': start_date.isoformat(),
            'end_date': end_date.isoformat(),
            'days': days
        },
        'visitors': {
            'total': total_visitors
        },
        'destinations': {
            'top_visited': [
                {'name': name, 'visits': visits} for name, visits in destination_visits
            ]
        },
        'bookings': {
            'total': total_bookings,
            'confirmed': confirmed_bookings,
            'revenue': float(total_revenue)
        },
        'sentiment': {
            'average_score': round(float(avg_sentiment), 3),
            'interpretation': interpret_sentiment(avg_sentiment)
        },
        'categories': {
            'popular': [
                {'category': cat, 'count': count} for cat, count in popular_categories
            ]
        },
        'guides': {
            'top_performers': [
                {
                    'name': name,
                    'rating': float(rating),
                    'booking_count': booking_count
                }
                for name, rating, booking_count in guide_performance
            ]
        },
        'vendors': {
            'top_performers': [
                {
                    'business_name': name,
                    'business_type': business_type,
                    'rating': float(rating),
                    'product_count': product_count
                }
                for name, business_type, rating, product_count in vendor_performance
            ]
        }
    }), 200

@analytics_bp.route('/analytics/trends', methods=['GET'])
def get_trends():
    """Get trend data over time"""
    metric_type = request.args.get('metric_type', 'bookings')  # bookings, visits, revenue
    days = request.args.get('days', 30, type=int)
    
    end_date = datetime.utcnow().date()
    start_date = end_date - timedelta(days=days)
    
    trends = []
    current_date = start_date
    
    while current_date <= end_date:
        if metric_type == 'bookings':
            count = Booking.query.filter(
                func.date(Booking.created_at) == current_date
            ).count()
            trends.append({'date': current_date.isoformat(), 'value': count})
        
        elif metric_type == 'revenue':
            revenue = db.session.query(func.sum(Booking.total_amount)).filter(
                func.date(Booking.created_at) == current_date,
                Booking.status.in_(['confirmed', 'completed'])
            ).scalar() or 0
            trends.append({'date': current_date.isoformat(), 'value': float(revenue)})
        
        current_date += timedelta(days=1)
    
    return jsonify({
        'metric_type': metric_type,
        'trends': trends
    }), 200

def interpret_sentiment(score):
    """Interpret sentiment score"""
    if score > 0.3:
        return 'very_positive'
    elif score > 0.1:
        return 'positive'
    elif score > -0.1:
        return 'neutral'
    elif score > -0.3:
        return 'negative'
    else:
        return 'very_negative'
