"""
Script to check SQLite database for user entries
"""
from app import create_app
from models import db, User, Destination
from datetime import datetime

app = create_app()

with app.app_context():
    print("\n" + "=" * 60)
    print("Database Check - Users")
    print("=" * 60)
    
    # Count users
    user_count = User.query.count()
    print(f"\nTotal Users: {user_count}")
    
    if user_count > 0:
        print("\nUser List:")
        print("-" * 60)
        users = User.query.all()
        for user in users:
            print(f"ID: {user.id}")
            print(f"  Username: {user.username}")
            print(f"  Email: {user.email}")
            print(f"  Role: {user.role}")
            print(f"  Verified: {user.is_verified}")
            print(f"  Created: {user.created_at}")
            print()
    else:
        print("\nNo users found in database.")
        print("Try registering a new user.")
    
    print("=" * 60)
    print("\nDatabase Check - Destinations")
    print("=" * 60)
    
    dest_count = Destination.query.count()
    print(f"\nTotal Destinations: {dest_count}")
    
    if dest_count > 0:
        print(f"\nSample destinations (first 5):")
        destinations = Destination.query.limit(5).all()
        for dest in destinations:
            print(f"  - {dest.name} ({dest.category})")
    else:
        print("\nNo destinations found in database.")
        print("Run: python populate_database.py to add destinations")
    
    print("=" * 60 + "\n")
