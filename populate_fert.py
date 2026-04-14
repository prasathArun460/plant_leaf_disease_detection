import json

data = {
  "f_01": {
    "name": "Orchard Health Plus",
    "type": "Organic Fertilizer",
    "description": "Rich in nitrogen and potassium to support fruit tree vitality and prevent nutrient deficiencies.",
    "uses": "Increases fruit yield, improves leaf vigor, and strengthens tree trunk health.",
    "applicable_plants": ["Apple", "Pear", "Peach", "Plum", "Citrus"],
    "image": "fert_orchard.jpg",
    "application_rate": "2 lbs per 100 sq ft",
    "frequency": "Once every 3 months during growing season"
  },
  "f_02": {
    "name": "Tomato Tone",
    "type": "Synthetic Fertilizer",
    "description": "Formulated specifically for nightshades to prevent blossom end rot and maximize fruit production.",
    "uses": "Boosts calcium uptake, promotes deep root health, and enhances tomato flavor.",
    "applicable_plants": ["Tomato", "Pepper", "Eggplant", "Potato"],
    "image": "fert_tomato.jpg",
    "application_rate": "1 cup per plant",
    "frequency": "Every 2-4 weeks during the growing season"
  },
  "f_03": {
    "name": "GreenLeaf Magic",
    "type": "Liquid Organic Fertilizer",
    "description": "A high-nitrogen liquid fertilizer for fast absorption and vibrant green foliage.",
    "uses": "Quickly corrects yellowing leaves and promotes lush vegetative growth.",
    "applicable_plants": ["Lettuce", "Spinach", "Kale", "Herbs"],
    "image": "fert_greenleaf.jpg",
    "application_rate": "1 tbsp per gallon of water",
    "frequency": "Every 2 weeks"
  },
  "f_04": {
    "name": "Bloom Booster",
    "type": "High Phosphorus Fertilizer",
    "description": "Designed to trigger heavy blooming and large, vibrant flowers.",
    "uses": "Increases the number of buds and lengthens the flowering period.",
    "applicable_plants": ["Roses", "Lilies", "Hibiscus", "Petunias"],
    "image": "fert_bloom.jpg",
    "application_rate": "1/2 cup per 10 sq ft",
    "frequency": "Once a month before and during bloom"
  },
  "f_05": {
    "name": "Root Revive",
    "type": "Mycorrhizal Inoculant",
    "description": "Contains beneficial fungi that form a symbiotic relationship with plant roots.",
    "uses": "Improves nutrient and water uptake, reduces transplant shock, and builds soil health.",
    "applicable_plants": ["Trees", "Shrubs", "Perennials", "Transplants"],
    "image": "fert_root.jpg",
    "application_rate": "2 tsp per gallon of soil",
    "frequency": "Once at planting or once per year"
  }
}

prefixes = ["Agro", "Bio", "Crops", "Eco", "Farm", "Green", "Harvest", "Leaf", "Max", "Nature", "Opti", "Plant", "Pure", "Root", "Soil", "Vita", "Yield", "Zen", "Pro", "Nutri"]
suffixes = ["Boost", "Guard", "Max", "Plus", "Pro", "Shield", "Tone", "Vital", "Grow", "Care", "Cure", "Defense", "Essence", "Force", "Blend", "Mix", "Food", "Elixir"]

import random
random.seed(42)

for i in range(6, 56):
    name = f"{random.choice(prefixes)}{random.choice(suffixes)}"
    t = random.choice(["Organic Fertilizer", "Synthetic Fertilizer", "Fungicide", "Insecticide", "Soil Conditioner", "Herbicide", "Micronutrient Spray", "Root Stimulator"])
    desc = f"Advanced {t.lower()} formulated to provide optimal crop protection and enhancement."
    uses = f"Maintains overall plant vigor, stops common issues, and supports optimal yield for agricultural production."
    plants = random.sample(["Tomato", "Apple", "Corn", "Grape", "Peach", "Strawberry", "Potato", "Cherry", "Pepper", "Soybean", "Wheat", "Citrus", "Blueberry", "Rice"], k=random.randint(2, 5))
    
    data[f"f_{i:02d}"] = {
        "name": name,
        "type": t,
        "description": desc,
        "uses": uses,
        "applicable_plants": plants,
        "image": "fert_default.jpg",
        "application_rate": f"{random.randint(1, 5)} oz per gallon",
        "frequency": f"Every {random.randint(1, 4)} weeks"
    }

# Explicitly add some known real ones for good measure
real_ones = [
    ("Neem Oil Extract", "Organic Insecticide", "Natural pesticide derived from neem tree seeds.", ["Tomato", "Pepper", "Rose", "Citrus"]),
    ("Copper Fungicide Spray", "Fungicide", "Controls fungal diseases like early blight, powdery mildew, and rust.", ["Tomato", "Apple", "Grape", "Peach"]),
    ("Bone Meal 4-12-0", "Organic Fertilizer", "Excellent natural source of phosphorus and calcium.", ["Onion", "Garlic", "Carrot", "Potato"]),
    ("Blood Meal 12-0-0", "Organic Fertilizer", "High-nitrogen source to quickly green up plants.", ["Corn", "Lettuce", "Spinach"]),
    ("Liquid Fish Emulsion", "Organic Fertilizer", "Fast-acting organic fertilizer for all-purpose use.", ["Tomato", "Cucumber", "Herbs"]),
    ("Insecticidal Soap", "Insecticide", "Effective against soft-bodied insects like aphids and mites.", ["Indoor Plants", "Roses", "Vegetables"]),
    ("Epsom Salt (Magnesium Sulfate)", "Micronutrient", "Provides a boost of magnesium to prevent yellowing.", ["Tomato", "Pepper", "Rose"]),
    ("Sulfur Dust", "Fungicide", "Controls powdery mildew and rust on various crops.", ["Grape", "Apple", "Strawberry"]),
    ("Bacillus thuringiensis (Bt)", "Biopesticide", "Targeted biological control for caterpillar pests.", ["Cabbage", "Broccoli", "Tomato"])
]

start_idx = 56
for r in real_ones:
    data[f"f_{start_idx:02d}"] = {
        "name": r[0],
        "type": r[1],
        "description": r[2],
        "uses": "Targeted application for specific crop needs.",
        "applicable_plants": r[3],
        "image": "fert_default.jpg",
        "application_rate": "Follow package instructions",
        "frequency": "As needed per label"
    }
    start_idx += 1

with open('fertilizer.json', 'w') as f:
    json.dump(data, f, indent=2)

print("Created", len(data), "entries in fertilizer.json")
