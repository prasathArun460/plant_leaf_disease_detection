import json

with open('c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\fertilizer.json', 'r') as f:
    fert_db = json.load(f)

new_medicines = {
    "m_01": {"name": "Captan 50WP", "type": "Fungicide", "description": "A broad-spectrum fungicide for control of plant diseases such as apple scab and leaf spot.", "uses": "Treats and prevents fungal infections.", "applicable_plants": ["Apple", "Cherry", "Strawberry", "Tomato"], "application_rate": "1 tbsp per gallon", "frequency": "Every 7-14 days", "image": "captan.jpg"},
    "m_02": {"name": "Neem Oil Extract", "type": "Organic Pesticide/Fungicide", "description": "Natural extract that disrupts insect growth and controls powdery mildew.", "uses": "Pest control and mildew prevention.", "applicable_plants": ["Rose", "Tomato", "Pepper", "Citrus"], "application_rate": "2 tbsp per gallon", "frequency": "Every 7-10 days", "image": "neem_oil.jpg"},
    "m_03": {"name": "Liquid Copper Fungicide", "type": "Fungicide", "description": "Highly effective at controlling early and late blight, leaf spot, and rust.", "uses": "Controls early/late blight, leaf spot, and downy mildew.", "applicable_plants": ["Tomato", "Potato", "Rose", "Grape"], "application_rate": "0.5 to 2.0 fluid ounces per gallon of water", "frequency": "Every 7-10 days", "image": "liquid_copper.jpg"},
    "m_04": {"name": "Myclobutanil 20EW", "type": "Systemic Fungicide", "description": "Provides systemic control of powdery mildew, rust, and leaf spot.", "uses": "Curative and preventative fungal control.", "applicable_plants": ["Apple", "Rose", "Grape"], "application_rate": "0.5 oz per gallon", "frequency": "Every 14 days", "image": "myclobutanil.jpg"},
    "m_05": {"name": "Sulfur Plant Fungicide", "type": "Organic Fungicide", "description": "Controls powdery mildew, rust, and scab on fruits and flowers.", "uses": "Controls powdery mildew and rust.", "applicable_plants": ["Apple", "Rose", "Grape", "Peach"], "application_rate": "3 tbsp per gallon", "frequency": "Every 10-14 days", "image": "sulfur.jpg"}
}

for k, v in new_medicines.items():
    fert_db[k] = v

with open('c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\fertilizer.json', 'w') as f:
    json.dump(fert_db, f, indent=2)

print("Medicines added to DB")
