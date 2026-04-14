import os
import sys
import json
from flask import Flask, render_template, request, jsonify, send_file, redirect, url_for, session
from fpdf import FPDF
import datetime

# ✅ ADD THIS (important for exe)
def get_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, filename)
    return os.path.join(os.path.abspath("."), filename)

template_dir = get_path('templates')
static_dir = get_path('static')

app = Flask(__name__, template_folder=template_dir, static_folder=static_dir)
app.secret_key = 'super_secret_anti_gravity_key'
app.config['UPLOAD_FOLDER'] = 'static/uploads/'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

def load_db():
    db = {}

    # ✅ FIXED PATH
    with open(get_path('database.json'), 'r') as file:
        db.update(json.load(file))

    try:
        with open(get_path('fertilizer.json'), 'r') as file:
            db['fertilizers'] = json.load(file)
    except FileNotFoundError:
        db['fertilizers'] = {}

    try:
        with open(get_path('user.json'), 'r') as file:
            db['users'] = json.load(file)
    except FileNotFoundError:
        db['users'] = {}

    return db


@app.route('/')
def home():
    db = load_db()
    return render_template('index.html', diseases=db['diseases'])


@app.route('/disease/<disease_id>')
def disease_detail(disease_id):
    db = load_db()
    disease = db['diseases'].get(disease_id)
    if not disease:
        return "Disease not found", 404
    return render_template('disease_detail.html', disease=disease)


@app.route('/fertilizers')
def fertilizers():
    db = load_db()
    return render_template('fertilizers.html', fertilizers=db['fertilizers'])


@app.route('/fertilizer/<fert_id>')
def fertilizer_detail(fert_id):
    db = load_db()
    fert = db['fertilizers'].get(fert_id)
    if not fert:
        return "Not found", 404
    return render_template('fertilizer_detail.html', fertilizer=fert)


@app.route('/admin', methods=['GET'])
def admin():
    if not session.get('user'):
        return redirect(url_for('login'))
    return render_template('admin.html')


@app.route('/add_entry', methods=['POST'])
def add_entry():
    if not session.get('user'):
        return jsonify({"error": "Unauthorized"}), 401

    data_type = request.form.get('type')
    name = request.form.get('name')
    description = request.form.get('description')

    db = load_db()

    if data_type == 'disease':
        new_id = name.lower().replace(' ', '_')
        db['diseases'][new_id] = {
            "name": name,
            "symptoms": description,
            "accuracy": "Manual Entry",
            "causes": "User reported",
            "treatment": "See specialist",
            "prevention": "Monitor closely"
        }

        # ✅ FIXED PATH
        with open(get_path('database.json'), 'w') as f:
            json.dump({'diseases': db['diseases']}, f, indent=2)

    else:
        new_id = f"f_{len(db['fertilizers'])+1}"
        db['fertilizers'][new_id] = {
            "name": name,
            "description": description,
            "type": "User added",
            "uses": "General purpose",
            "applicable_plants": ["Various"],
            "application_rate": "N/A",
            "frequency": "N/A"
        }

        # ✅ FIXED PATH
        with open(get_path('fertilizer.json'), 'w') as f:
            json.dump(db['fertilizers'], f, indent=2)

    return redirect(url_for('home'))


@app.route('/diagnosis', methods=['GET'])
def diagnosis():
    db = load_db()
    return render_template('diagnosis.html', diseases=db['diseases'])


@app.route('/predict', methods=['POST'])
def predict():
    import base64
    from werkzeug.utils import secure_filename

    db = load_db()
    camera_data = request.form.get('camera_data')
    image_file = request.files.get('file')

    render_path = "images/hero.png"

    if camera_data:
        header, encoded = camera_data.split(",", 1)
        data = base64.b64decode(encoded)
        filename = f"capture_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        with open(filepath, "wb") as f:
            f.write(data)
        render_path = f"uploads/{filename}"

    elif image_file and image_file.filename != '':
        filename = secure_filename(image_file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image_file.save(filepath)
        render_path = f"uploads/{filename}"

    simulated_disease_id = "tomato_blight"
    disease_info = db['diseases'].get(simulated_disease_id, {})
    disease_info['id'] = simulated_disease_id

    medicines = {}
    recommended_id = disease_info.get("recommended_fertilizer_id")

    if recommended_id and recommended_id in db.get('fertilizers', {}):
        medicines[recommended_id] = db['fertilizers'][recommended_id]

    for k, v in db.get('fertilizers', {}).items():
        for plant in v.get('applicable_plants', []):
            if plant.lower() in disease_info.get('name', '').lower():
                medicines[k] = v

    return render_template('results.html', disease=disease_info, image_path=render_path, medicines=medicines)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        action = request.form.get('action')
        username = request.form.get('username')
        password = request.form.get('password')

        db = load_db()

        if action == 'login':
            for uid, user in db['users'].items():
                if user['username'] == username:
                    if user['password'] == password:
                        session['user'] = username
                        return redirect(url_for('home'))
                    else:
                        return render_template('login.html', error="Invalid password.")

            new_id = f"user{len(db['users'])+1}"
            db['users'][new_id] = {"username": username, "password": password}

            # ✅ FIXED PATH
            with open(get_path('user.json'), 'w') as f:
                json.dump(db['users'], f, indent=2)

            session['user'] = username
            return redirect(url_for('home'))

    return render_template('login.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


@app.route('/help', methods=['GET', 'POST'])
def help_page():
    if request.method == 'POST':
        email = request.form.get('email')
        description = request.form.get('description')
        print(f"Email from {email}: {description}")
        return render_template('help.html', success=True)
    return render_template('help.html')


@app.route('/download-report/<disease_id>')
def download_report(disease_id):
    db = load_db()
    disease_info = db['diseases'].get(disease_id)

    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Arial", size=12)

    pdf.cell(200, 10, txt=disease_info['name'], ln=True)

    report_path = os.path.join(app.config['UPLOAD_FOLDER'], f"{disease_id}.pdf")
    pdf.output(report_path)

    return send_file(report_path, as_attachment=True)


if __name__ == '__main__':
    # Disable debug reloader which breaks PyInstaller EXEs
    app.run(debug=False, port=5000)