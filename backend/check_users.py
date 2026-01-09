"""
Quick script to check if users are registered in the database
"""
import sqlite3
import os
from pathlib import Path

# Find the database file
db_path = Path(__file__).parent / 'instance' / 'tourism.db'
if not db_path.exists():
    db_path = Path(__file__).parent / 'tourism.db'

if not db_path.exists():
    print("❌ Database file not found!")
    print(f"   Looked in: {db_path}")
    print("\nMake sure the Flask app has been run at least once to create the database.")
    exit(1)

print(f"📁 Database location: {db_path}")
print("=" * 60)

try:
    conn = sqlite3.connect(str(db_path))
    cursor = conn.cursor()
    
    # Check users table
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    if not cursor.fetchone():
        print("❌ Users table does not exist!")
        print("   Run the Flask app to create tables: python app.py")
        conn.close()
        exit(1)
    
    # Get user count
    cursor.execute("SELECT COUNT(*) FROM users")
    user_count = cursor.fetchone()[0]
    
    print(f"\n👥 Total Users: {user_count}")
    
    if user_count > 0:
        print("\n📋 User Details:")
        print("-" * 60)
        cursor.execute("SELECT id, username, email, role, is_verified, created_at FROM users")
        users = cursor.fetchall()
        
        for user in users:
            user_id, username, email, role, is_verified, created_at = user
            print(f"\nID: {user_id}")
            print(f"  Username: {username}")
            print(f"  Email: {email}")
            print(f"  Role: {role}")
            print(f"  Verified: {is_verified}")
            print(f"  Created: {created_at}")
    else:
        print("\n⚠️  No users found in database.")
        print("   Try registering a user through the frontend or API.")
    
    # Check destinations
    cursor.execute("SELECT COUNT(*) FROM destinations")
    dest_count = cursor.fetchone()[0]
    print(f"\n🏛️  Total Destinations: {dest_count}")
    
    if dest_count > 0:
        cursor.execute("SELECT name, category FROM destinations LIMIT 5")
        destinations = cursor.fetchall()
        print("\n   Sample destinations:")
        for name, category in destinations:
            print(f"     - {name} ({category})")
    else:
        print("\n   No destinations found. Run: python populate_database.py")
    
    conn.close()
    print("\n" + "=" * 60)
    print("✅ Database check complete!")
    
except sqlite3.Error as e:
    print(f"❌ Database error: {e}")
    exit(1)
