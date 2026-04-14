import os
import shutil

base_dir = r"c:\Users\kpras\OneDrive\Desktop\plantHealth"
static_images = os.path.join(base_dir, "static", "images")

os.makedirs(static_images, exist_ok=True)

logo_src = r"C:\Users\kpras\.gemini\antigravity\brain\1dc134df-03a4-4815-aa96-1922370f6625\plant_health_logo_1773993593291.png"
hero_src = r"C:\Users\kpras\.gemini\antigravity\brain\1dc134df-03a4-4815-aa96-1922370f6625\plant_health_hero_1773993611302.png"

if os.path.exists(logo_src):
    shutil.copy(logo_src, os.path.join(static_images, "logo.png"))
    
if os.path.exists(hero_src):
    shutil.copy(hero_src, os.path.join(static_images, "hero.png"))

print("Setup complete.")
