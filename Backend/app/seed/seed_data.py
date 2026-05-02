from app.db.mongodb import db
from app.models.helpers import now_utc

categories = [
    {
        "name": "Treadmills",
        "slug": "treadmills",
        "description": "Running machines for home and commercial training.",
        "image": "https://images.unsplash.com/photo-1538805060514-97d9cc17730c?auto=format&fit=crop&w=1000&q=85",
        "isActive": True
    },
    {
        "name": "Bikes",
        "slug": "exercise-bikes",
        "description": "Connected cycling, ride classes and indoor endurance.",
        "image": "https://images.unsplash.com/photo-1594737625785-a6cbdabd333c?auto=format&fit=crop&w=1000&q=85",
        "isActive": True
    },
    {
        "name": "Strength",
        "slug": "strength",
        "description": "Premium strength equipment and multi gyms.",
        "image": "https://images.unsplash.com/photo-1540497077202-7c8a3999166f?auto=format&fit=crop&w=1000&q=85",
        "isActive": True
    },
    {
        "name": "Accessories",
        "slug": "accessories",
        "description": "Mats, bands, dumbbells, kettlebells and training tools.",
        "image": "https://images.unsplash.com/photo-1517963879433-6ad2b056d712?auto=format&fit=crop&w=1000&q=85",
        "isActive": True
    }
]

products = [
    {
        "name": "Technogym MyRun",
        "slug": "technogym-myrun",
        "category": "Treadmills",
        "price": "₹4,00,000",
        "numericPrice": 400000,
        "tag": "Home bestseller",
        "description": "Compact connected treadmill with guided running and refined design.",
        "shortDescription": "Compact connected treadmill.",
        "image": "https://images.unsplash.com/photo-1571019614242-c5c5dee9f50b?auto=format&fit=crop&w=1200&q=85",
        "gallery": [],
        "specs": ["Compact footprint", "Connected app training", "Quiet home operation", "Premium display support"],
        "features": ["Smart training", "Modern design", "Home ready"],
        "stock": 10,
        "isFeatured": True,
        "isActive": True
    },
    {
        "name": "Run Personal",
        "slug": "run-personal",
        "category": "Treadmills",
        "price": "₹8,90,000",
        "numericPrice": 890000,
        "tag": "Designer line",
        "description": "Luxury treadmill for villas, suites and high-end training rooms.",
        "shortDescription": "Luxury treadmill.",
        "image": "https://images.unsplash.com/photo-1571019613914-85f342c6a11e?auto=format&fit=crop&w=1200&q=85",
        "gallery": [],
        "specs": ["Large running surface", "Luxury finish", "Entertainment ready", "Professional motor"],
        "features": ["Luxury finish", "Premium console", "Professional motor"],
        "stock": 4,
        "isFeatured": True,
        "isActive": True
    },
    {
        "name": "Technogym Bike",
        "slug": "technogym-bike",
        "category": "Bikes",
        "price": "₹4,25,000",
        "numericPrice": 425000,
        "tag": "Connected",
        "description": "Premium indoor bike with immersive training and sleek home form factor.",
        "shortDescription": "Premium indoor bike.",
        "image": "https://images.unsplash.com/photo-1594737625785-a6cbdabd333c?auto=format&fit=crop&w=1200&q=85",
        "gallery": [],
        "specs": ["Live workouts", "Silent resistance", "Compact design", "Connected console"],
        "features": ["Connected riding", "Silent usage", "Compact design"],
        "stock": 7,
        "isFeatured": True,
        "isActive": True
    },
    {
        "name": "Skillrow",
        "slug": "skillrow",
        "category": "Rower",
        "price": "₹4,80,000",
        "numericPrice": 480000,
        "tag": "Full body",
        "description": "Athletic rowing machine for endurance, strength and total body training.",
        "shortDescription": "Full body rowing machine.",
        "image": "https://images.unsplash.com/photo-1599058917212-d750089bc07e?auto=format&fit=crop&w=1200&q=85",
        "gallery": [],
        "specs": ["Aquafeel resistance", "Power training", "Compact frame", "Team workouts"],
        "features": ["Full body training", "Power tracking", "Commercial grade"],
        "stock": 5,
        "isFeatured": True,
        "isActive": True
    },
    {
        "name": "Technogym Bench",
        "slug": "technogym-bench",
        "category": "Strength",
        "price": "₹1,65,000",
        "numericPrice": 165000,
        "tag": "Home gym essential",
        "description": "Compact bench with hidden tools for complete functional home training.",
        "shortDescription": "Compact workout bench.",
        "image": "https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?auto=format&fit=crop&w=1200&q=85",
        "gallery": [],
        "specs": ["Integrated tools", "Small footprint", "Full body workouts", "Designer finish"],
        "features": ["Compact storage", "Functional tools", "Home ready"],
        "stock": 12,
        "isFeatured": True,
        "isActive": True
    }
]


def seed_collection(collection, data):
    collection.delete_many({})
    now = now_utc()

    for item in data:
        item["createdAt"] = now
        item["updatedAt"] = now

    collection.insert_many(data)


def main():
    print("Seeding MongoDB data...")
    seed_collection(db.categories, categories)
    seed_collection(db.products, products)
    print("Seeding completed successfully.")


if __name__ == "__main__":
    main()
