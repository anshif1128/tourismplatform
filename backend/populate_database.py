"""
Script to populate the database with Tamil Nadu tourist destinations
"""
from app import create_app
from models import db, Destination, User, Guide, Vendor, Product
from datetime import datetime

# Tamil Nadu tourist destinations data
DESTINATIONS = [
    # Historical & Monumental Places
    {
        "name": "Meenakshi Amman Temple, Madurai",
        "description": "An ancient Hindu temple dedicated to Goddess Meenakshi and Lord Sundareshwarar. One of the most significant temples in Tamil Nadu, known for its stunning architecture and colorful gopurams.",
        "category": "historical",
        "latitude": 9.9196,
        "longitude": 78.1193,
        "address": "Madurai Main, Madurai, Tamil Nadu 625001",
        "entry_fee": 50,
        "opening_hours": {"opening": "05:00", "closing": "12:30", "evening_opening": "16:00", "evening_closing": "21:30"},
        "images": ["https://example.com/meenakshi-temple.jpg"]
    },
    {
        "name": "Brihadeeswara Temple, Thanjavur",
        "description": "A UNESCO World Heritage Site built by Raja Raja Chola I. Known as the 'Big Temple', it's a masterpiece of Dravidian architecture and one of the largest temples in India.",
        "category": "historical",
        "latitude": 10.7827,
        "longitude": 79.1318,
        "address": "Brahadeeswara Temple, Thanjavur, Tamil Nadu 613007",
        "entry_fee": 25,
        "opening_hours": {"opening": "06:00", "closing": "12:30", "evening_opening": "16:00", "evening_closing": "20:30"},
        "images": ["https://example.com/brihadeeswara-temple.jpg"]
    },
    {
        "name": "Group of Monuments at Mahabalipuram",
        "description": "A UNESCO World Heritage Site featuring rock-cut temples, monolithic rathas, and bas-relief sculptures from the 7th-8th century Pallava dynasty.",
        "category": "historical",
        "latitude": 12.6168,
        "longitude": 80.1927,
        "address": "Mahabalipuram, Tamil Nadu 603104",
        "entry_fee": 40,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/mahabalipuram.jpg"]
    },
    {
        "name": "Gangaikonda Cholapuram",
        "description": "An 11th-century temple built by Rajendra Chola I, showcasing exquisite Chola architecture and sculptures.",
        "category": "historical",
        "latitude": 11.2050,
        "longitude": 79.4492,
        "address": "Gangaikonda Cholapuram, Tamil Nadu 612901",
        "entry_fee": 25,
        "opening_hours": {"opening": "06:00", "closing": "19:00"},
        "images": ["https://example.com/gangaikonda.jpg"]
    },
    {
        "name": "Rock Fort Temple, Trichy",
        "description": "A historic fort and temple complex built on an ancient rock, offering panoramic views of Trichy city.",
        "category": "historical",
        "latitude": 10.8269,
        "longitude": 78.6928,
        "address": "Rockfort, Trichy, Tamil Nadu 620001",
        "entry_fee": 10,
        "opening_hours": {"opening": "06:00", "closing": "20:00"},
        "images": ["https://example.com/rockfort.jpg"]
    },
    {
        "name": "Vivekananda Rock Memorial, Kanyakumari",
        "description": "A monument built on a rock where Swami Vivekananda attained enlightenment. Located at the southernmost tip of India.",
        "category": "historical",
        "latitude": 8.0768,
        "longitude": 77.5522,
        "address": "Kanyakumari, Tamil Nadu 629702",
        "entry_fee": 30,
        "opening_hours": {"opening": "07:00", "closing": "17:00"},
        "images": ["https://example.com/vivekananda-rock.jpg"]
    },
    {
        "name": "Thirumalai Nayakkar Palace, Madurai",
        "description": "A 17th-century palace built by King Thirumalai Nayak, showcasing Indo-Saracenic architecture.",
        "category": "historical",
        "latitude": 9.9167,
        "longitude": 78.1197,
        "address": "Palace Road, Madurai, Tamil Nadu 625001",
        "entry_fee": 50,
        "opening_hours": {"opening": "09:00", "closing": "17:00"},
        "images": ["https://example.com/thirumalai-palace.jpg"]
    },
    {
        "name": "Airavatesvara Temple, Darasuram",
        "description": "A UNESCO World Heritage Site built by Raja Raja Chola II, known for its intricate carvings and architectural excellence.",
        "category": "historical",
        "latitude": 10.9481,
        "longitude": 79.3561,
        "address": "Darasuram, Kumbakonam, Tamil Nadu 612702",
        "entry_fee": 25,
        "opening_hours": {"opening": "06:00", "closing": "19:00"},
        "images": ["https://example.com/airavatesvara.jpg"]
    },
    
    # Eco-Tourism Places
    {
        "name": "Ooty (Udhagamandalam)",
        "description": "The Queen of Hill Stations, famous for tea plantations, botanical gardens, and cool climate. Perfect for nature lovers and families.",
        "category": "eco-tourism",
        "latitude": 11.4102,
        "longitude": 76.6950,
        "address": "Ooty, Nilgiris District, Tamil Nadu 643001",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "20:00"},
        "images": ["https://example.com/ooty.jpg"]
    },
    {
        "name": "Kodaikanal",
        "description": "The Princess of Hill Stations, known for its pristine lakes, lush forests, and scenic beauty. Ideal for trekking and nature walks.",
        "category": "eco-tourism",
        "latitude": 10.2381,
        "longitude": 77.4892,
        "address": "Kodaikanal, Dindigul District, Tamil Nadu 624101",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "20:00"},
        "images": ["https://example.com/kodaikanal.jpg"]
    },
    {
        "name": "Mudumalai National Park",
        "description": "A wildlife sanctuary home to elephants, tigers, leopards, and diverse bird species. Part of the Nilgiri Biosphere Reserve.",
        "category": "eco-tourism",
        "latitude": 11.5986,
        "longitude": 76.5614,
        "address": "Mudumalai, Nilgiris District, Tamil Nadu 643223",
        "entry_fee": 250,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/mudumalai.jpg"]
    },
    {
        "name": "Anamalai Tiger Reserve",
        "description": "A protected area known for its rich biodiversity, elephant corridors, and tiger population. Offers jungle safari and nature trails.",
        "category": "eco-tourism",
        "latitude": 10.5333,
        "longitude": 77.0667,
        "address": "Pollachi, Coimbatore District, Tamil Nadu 642001",
        "entry_fee": 200,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/anamalai.jpg"]
    },
    {
        "name": "Kalakad Mundanthurai Tiger Reserve",
        "description": "One of the largest tiger reserves in Tamil Nadu, famous for its evergreen forests and diverse wildlife including tigers, elephants, and gaur.",
        "category": "eco-tourism",
        "latitude": 8.5472,
        "longitude": 77.3389,
        "address": "Tirunelveli District, Tamil Nadu 627352",
        "entry_fee": 200,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/kalakad.jpg"]
    },
    {
        "name": "Yercaud",
        "description": "A charming hill station known for coffee plantations, orange groves, and scenic viewpoints. The 'Poor Man's Ooty'.",
        "category": "eco-tourism",
        "latitude": 11.7789,
        "longitude": 78.2125,
        "address": "Yercaud, Salem District, Tamil Nadu 636601",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "20:00"},
        "images": ["https://example.com/yercaud.jpg"]
    },
    {
        "name": "Valparai",
        "description": "A pristine hill station surrounded by tea and coffee plantations, waterfalls, and forests. Known as the 'Switzerland of Tamil Nadu'.",
        "category": "eco-tourism",
        "latitude": 10.3256,
        "longitude": 76.9519,
        "address": "Valparai, Coimbatore District, Tamil Nadu 642127",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "20:00"},
        "images": ["https://example.com/valparai.jpg"]
    },
    {
        "name": "Courtallam Falls",
        "description": "Known as the 'Spa of South India', these waterfalls are famous for their therapeutic properties and scenic beauty.",
        "category": "eco-tourism",
        "latitude": 8.9378,
        "longitude": 77.2769,
        "address": "Courtallam, Tenkasi District, Tamil Nadu 627802",
        "entry_fee": 20,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/courtallam.jpg"]
    },
    {
        "name": "Hogenakkal Falls",
        "description": "The 'Niagara of India', where the Kaveri River drops dramatically. Famous for coracle rides and natural beauty.",
        "category": "eco-tourism",
        "latitude": 12.1167,
        "longitude": 77.7667,
        "address": "Hogenakkal, Dharmapuri District, Tamil Nadu 636810",
        "entry_fee": 30,
        "opening_hours": {"opening": "06:00", "closing": "18:00"},
        "images": ["https://example.com/hogenakkal.jpg"]
    },
    
    # Cultural Places
    {
        "name": "Kapaleeshwarar Temple, Chennai",
        "description": "A beautiful Dravidian-style temple dedicated to Lord Shiva, known for its colorful gopuram and rich cultural heritage.",
        "category": "cultural",
        "latitude": 13.0347,
        "longitude": 80.2689,
        "address": "Mylapore, Chennai, Tamil Nadu 600004",
        "entry_fee": 0,
        "opening_hours": {"opening": "05:30", "closing": "12:00", "evening_opening": "16:00", "evening_closing": "21:00"},
        "images": ["https://example.com/kapaleeshwarar.jpg"]
    },
    {
        "name": "Rameswaram Temple",
        "description": "One of the Char Dham pilgrimage sites, famous for its long corridors and the Ramanathaswamy Temple.",
        "category": "cultural",
        "latitude": 9.2881,
        "longitude": 79.3172,
        "address": "Rameswaram, Ramanathapuram District, Tamil Nadu 623526",
        "entry_fee": 0,
        "opening_hours": {"opening": "05:00", "closing": "13:00", "evening_opening": "15:00", "evening_closing": "21:00"},
        "images": ["https://example.com/rameswaram.jpg"]
    },
    {
        "name": "Chidambaram Nataraja Temple",
        "description": "An ancient temple dedicated to Lord Nataraja (Shiva as the cosmic dancer), an important center of Saivism.",
        "category": "cultural",
        "latitude": 11.3994,
        "longitude": 79.6917,
        "address": "Chidambaram, Cuddalore District, Tamil Nadu 608001",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "12:00", "evening_opening": "16:30", "evening_closing": "22:00"},
        "images": ["https://example.com/chidambaram.jpg"]
    },
    {
        "name": "Thanjavur Royal Palace",
        "description": "A magnificent palace complex showcasing the architectural grandeur of the Nayak and Maratha rulers of Thanjavur.",
        "category": "cultural",
        "latitude": 10.7870,
        "longitude": 79.1378,
        "address": "Thanjavur, Tamil Nadu 613001",
        "entry_fee": 100,
        "opening_hours": {"opening": "09:00", "closing": "17:00"},
        "images": ["https://example.com/thanjavur-palace.jpg"]
    },
    {
        "name": "Srirangam Temple",
        "description": "The largest functioning Hindu temple in the world, dedicated to Lord Ranganatha (Vishnu). Known for its 7 concentric walls.",
        "category": "cultural",
        "latitude": 10.8625,
        "longitude": 78.6911,
        "address": "Srirangam, Trichy, Tamil Nadu 620006",
        "entry_fee": 0,
        "opening_hours": {"opening": "06:00", "closing": "21:00"},
        "images": ["https://example.com/srirangam.jpg"]
    },
    {
        "name": "Marina Beach, Chennai",
        "description": "India's longest urban beach, stretching 13 km along the Bay of Bengal. Perfect for evening walks and cultural activities.",
        "category": "cultural",
        "latitude": 13.0475,
        "longitude": 80.2832,
        "address": "Marina Beach, Chennai, Tamil Nadu 600004",
        "entry_fee": 0,
        "opening_hours": {"opening": "05:00", "closing": "22:00"},
        "images": ["https://example.com/marina-beach.jpg"]
    },
    
    # Tribal Heritage Places
    {
        "name": "Nilgiri Tribal Heritage, Ooty",
        "description": "Experience the rich culture and traditions of Nilgiri tribal communities including Toda, Badaga, and Kota tribes.",
        "category": "tribal",
        "latitude": 11.4102,
        "longitude": 76.6950,
        "address": "Ooty, Nilgiris District, Tamil Nadu 643001",
        "entry_fee": 50,
        "opening_hours": {"opening": "09:00", "closing": "17:00"},
        "images": ["https://example.com/nilgiri-tribal.jpg"]
    },
    {
        "name": "Toda Huts, Ooty",
        "description": "Traditional Toda tribal settlements showcasing unique barrel-vaulted huts and the lifestyle of the indigenous Toda community.",
        "category": "tribal",
        "latitude": 11.3800,
        "longitude": 76.7200,
        "address": "Kotagiri Road, Ooty, Tamil Nadu 643001",
        "entry_fee": 30,
        "opening_hours": {"opening": "09:00", "closing": "17:00"},
        "images": ["https://example.com/toda-huts.jpg"]
    },
    {
        "name": "Annamalai Tribal Village",
        "description": "Experience the authentic lifestyle of the indigenous communities in the Anamalai region, known for their traditional crafts and culture.",
        "category": "tribal",
        "latitude": 10.5333,
        "longitude": 77.0667,
        "address": "Pollachi, Coimbatore District, Tamil Nadu 642001",
        "entry_fee": 100,
        "opening_hours": {"opening": "09:00", "closing": "17:00"},
        "images": ["https://example.com/annamalai-tribal.jpg"]
    },
]

def populate_destinations():
    """Populate the database with Tamil Nadu destinations"""
    app = create_app()
    
    with app.app_context():
        # Check if destinations already exist
        existing_count = Destination.query.count()
        if existing_count > 0:
            print(f"Database already has {existing_count} destinations.")
            response = input("Do you want to add more destinations? (y/n): ")
            if response.lower() != 'y':
                print("Skipping destination population.")
                return
        
        print("Adding Tamil Nadu tourist destinations to database...")
        
        added_count = 0
        for dest_data in DESTINATIONS:
            # Check if destination already exists
            existing = Destination.query.filter_by(name=dest_data["name"]).first()
            if existing:
                print(f"  Skipping '{dest_data['name']}' - already exists")
                continue
            
            destination = Destination(
                name=dest_data["name"],
                description=dest_data["description"],
                category=dest_data["category"],
                latitude=dest_data["latitude"],
                longitude=dest_data["longitude"],
                address=dest_data.get("address", ""),
                entry_fee=dest_data.get("entry_fee", 0),
                opening_hours=dest_data.get("opening_hours"),
                images=dest_data.get("images", []),
                rating=0.0,
                visit_count=0
            )
            
            db.session.add(destination)
            added_count += 1
            print(f"  ✓ Added: {dest_data['name']} ({dest_data['category']})")
        
        db.session.commit()
        print(f"\n✓ Successfully added {added_count} destinations to the database!")
        print(f"  Total destinations in database: {Destination.query.count()}")

def create_sample_data():
    """Create sample guides, vendors, and products"""
    app = create_app()
    
    with app.app_context():
        # Create sample guide
        guide_user = User.query.filter_by(username='sample_guide').first()
        if not guide_user:
            guide_user = User(
                username='sample_guide',
                email='guide@example.com',
                role='guide'
            )
            guide_user.set_password('password123')
            db.session.add(guide_user)
            db.session.flush()
            
            guide = Guide(
                user_id=guide_user.id,
                name='Rajesh Kumar',
                languages=['Tamil', 'English', 'Hindi'],
                specializations=['historical', 'cultural'],
                hourly_rate=500.0,
                bio='Experienced guide with 10 years of experience in Tamil Nadu tourism',
                verification_status='verified'
            )
            db.session.add(guide)
            print("  ✓ Added sample guide")
        
        # Create sample vendor
        vendor_user = User.query.filter_by(username='sample_vendor').first()
        if not vendor_user:
            vendor_user = User(
                username='sample_vendor',
                email='vendor@example.com',
                role='vendor'
            )
            vendor_user.set_password('password123')
            db.session.add(vendor_user)
            db.session.flush()
            
            vendor = Vendor(
                user_id=vendor_user.id,
                business_name='Tamil Nadu Handicrafts',
                business_type='handicrafts',
                description='Authentic tribal and traditional handicrafts from Tamil Nadu',
                location={'latitude': 13.0827, 'longitude': 80.2707},
                verification_status='verified'
            )
            db.session.add(vendor)
            db.session.flush()
            
            # Add sample products
            products = [
                Product(
                    vendor_id=vendor.id,
                    name='Toda Embroidery Shawl',
                    description='Handwoven shawl with traditional Toda tribal embroidery',
                    category='handicraft',
                    price=2500.0,
                    stock=10,
                    images=[]
                ),
                Product(
                    vendor_id=vendor.id,
                    name='Thanjavur Painting',
                    description='Traditional Thanjavur art painting on wood',
                    category='handicraft',
                    price=3500.0,
                    stock=5,
                    images=[]
                ),
            ]
            for product in products:
                db.session.add(product)
            print("  ✓ Added sample vendor with products")
        
        db.session.commit()
        print("  ✓ Sample data created successfully!")

if __name__ == '__main__':
    print("=" * 60)
    print("Tamil Nadu Tourism Database Population Script")
    print("=" * 60)
    print()
    
    # Populate destinations
    populate_destinations()
    
    print()
    response = input("Do you want to create sample guides and vendors? (y/n): ")
    if response.lower() == 'y':
        create_sample_data()
    
    print()
    print("=" * 60)
    print("Database population completed!")
    print("=" * 60)
