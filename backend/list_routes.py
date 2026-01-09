"""
Script to list all registered routes
"""
from app import create_app

app = create_app()

print("\n" + "=" * 60)
print("Registered Routes:")
print("=" * 60)

with app.app_context():
    for rule in app.url_map.iter_rules():
        methods = ','.join(sorted(rule.methods - {'OPTIONS', 'HEAD'}))
        print(f"{rule.endpoint:40s} {methods:20s} {rule}")
    
print("=" * 60)
print(f"Total routes: {len(list(app.url_map.iter_rules()))}")
print("=" * 60 + "\n")
