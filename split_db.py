import json

path = r'c:\Users\kpras\OneDrive\Desktop\plantHealth\database.json'
with open(path, 'r') as f:
    db = json.load(f)

with open(r'c:\Users\kpras\OneDrive\Desktop\plantHealth\user.json', 'w') as f:
    json.dump(db.get('users', {}), f, indent=2)

with open(r'c:\Users\kpras\OneDrive\Desktop\plantHealth\fertilizer.json', 'w') as f:
    json.dump(db.get('fertilizers', {}), f, indent=2)

# Keep only diseases in database.json
with open(path, 'w') as f:
    json.dump({'diseases': db.get('diseases', {})}, f, indent=2)
