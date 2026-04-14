import json
import shutil

shutil.copy("C:\\Users\\kpras\\.gemini\\antigravity\\brain\\bf4382b8-91bf-4724-aabf-4c26ca500f5f\\professional_hero_1774090973930.png", "c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\static\\images\\hero.png")

with open('c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\database.json', 'r') as f:
    db = json.load(f)

# Add lot of medicines (fertilizers / treatments)
new_medicines = {
    "m_01": {"name": "Captan 50WP", "type": "Fungicide", "description": "A broad-spectrum fungicide for control of plant diseases such as apple scab and leaf spot.", "uses": "Treats and prevents fungal infections.", "applicable_plants": ["Apple", "Cherry", "Strawberry", "Tomato"], "application_rate": "1 tbsp per gallon", "frequency": "Every 7-14 days", "image": "captan.jpg"},
    "m_02": {"name": "Neem Oil Extract", "type": "Organic Pesticide/Fungicide", "description": "Natural extract that disrupts insect growth and controls powdery mildew.", "uses": "Pest control and mildew prevention.", "applicable_plants": ["Rose", "Tomato", "Pepper", "Citrus"], "application_rate": "2 tbsp per gallon", "frequency": "Every 7-10 days", "image": "neem_oil.jpg"},
    "m_03": {"name": "Liquid Copper Fungicide", "type": "Fungicide", "description": "Highly effective at controlling early and late blight, leaf spot, and rust.", "uses": "Controls early/late blight, leaf spot, and downy mildew.", "applicable_plants": ["Tomato", "Potato", "Rose", "Grape"], "application_rate": "0.5 to 2.0 fluid ounces per gallon of water", "frequency": "Every 7-10 days", "image": "liquid_copper.jpg"},
    "m_04": {"name": "Myclobutanil 20EW", "type": "Systemic Fungicide", "description": "Provides systemic control of powdery mildew, rust, and leaf spot.", "uses": "Curative and preventative fungal control.", "applicable_plants": ["Apple", "Rose", "Grape"], "application_rate": "0.5 oz per gallon", "frequency": "Every 14 days", "image": "myclobutanil.jpg"},
    "m_05": {"name": "Sulfur Plant Fungicide", "type": "Organic Fungicide", "description": "Controls powdery mildew, rust, and scab on fruits and flowers.", "uses": "Controls powdery mildew and rust.", "applicable_plants": ["Apple", "Rose", "Grape", "Peach"], "application_rate": "3 tbsp per gallon", "frequency": "Every 10-14 days", "image": "sulfur.jpg"},
    "m_06": {"name": "Triforine EC", "type": "Fungicide", "description": "Excellent control for black spot and powdery mildew on ornamentals.", "uses": "Prevents and cures black spot.", "applicable_plants": ["Rose", "Ornamentals"], "application_rate": "1 tbsp per gallon", "frequency": "Every 7-14 days", "image": "triforine.jpg"},
    "m_07": {"name": "Agri-Mycin 17", "type": "Bactericide", "description": "Antibiotic for control of bacterial diseases like fire blight and citrus canker.", "uses": "Controls bacterial infections.", "applicable_plants": ["Apple", "Pear", "Citrus", "Tomato"], "application_rate": "1 tsp per gallon", "frequency": "Every 3-4 days during bloom", "image": "agrimycin.jpg"},
    "m_08": {"name": "Bacillus subtilis", "type": "Biological Fungicide", "description": "Uses beneficial bacteria to suppress and control fungal diseases.", "uses": "Broad-spectrum disease control.", "applicable_plants": ["Various", "Vegetables", "Fruits"], "application_rate": "2 oz per gallon", "frequency": "Every 7 days", "image": "bacillus.jpg"},
    "m_09": {"name": "Tebuconazole 3.6F", "type": "Systemic Fungicide", "description": "Advanced systemic fungicide offering lasting control of leaf spot and rusts.", "uses": "Long-lasting fungal prevention.", "applicable_plants": ["Rose", "Wheat", "Peanuts", "Stone Fruits"], "application_rate": "0.4 oz per gallon", "frequency": "Every 14 days", "image": "tebuconazole.jpg"},
    "m_10": {"name": "Chlorothalonil 720", "type": "Broad Spectrum Fungicide", "description": "A very popular preventative fungicide for blights, spots, and rusts.", "uses": "Prevents mostly early blight and powdery mildew.", "applicable_plants": ["Tomato", "Potato", "Rose", "Cucumber"], "application_rate": "1 tsp per gallon", "frequency": "Every 7-10 days", "image": "chlorothalonil.jpg"}
}

# Add default fertilizer
if "medicines" not in db:
    db["medicines"] = {}

for k, v in new_medicines.items():
    if k not in db["fertilizers"]:
        db["fertilizers"][k] = v

with open('c:\\Users\\kpras\\OneDrive\\Desktop\\plantHealth\\database.json', 'w') as f:
    json.dump(db, f, indent=2)

print("Updated database and copied image successfully.")
