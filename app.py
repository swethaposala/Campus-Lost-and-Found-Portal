import os
from flask import Flask, render_template, request, redirect, url_for
from werkzeug.utils import secure_filename

app = Flask(__name__)

# Configure upload folder
UPLOAD_FOLDER = 'static/uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# In-memory storage
lost_items = []
found_items = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/report_lost', methods=['POST'])
def report_lost():
    title = request.form['title']
    description = request.form['description']
    location = request.form['location']
    image = request.files['image']
    image_filename = ''
    if image:
        image_filename = secure_filename(image.filename)
        image.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))
    lost_items.append({
        'title': title,
        'description': description,
        'location': location,
        'image': image_filename
    })
    return redirect(url_for('show_lost'))

@app.route('/report_found', methods=['POST'])
def report_found():
    title = request.form['title']
    description = request.form['description']
    location = request.form['location']
    image = request.files['image']
    image_filename = ''
    if image:
        image_filename = secure_filename(image.filename)
        image.save(os.path.join(app.config['UPLOAD_FOLDER'], image_filename))
    found_items.append({
        'title': title,
        'description': description,
        'location': location,
        'image': image_filename
    })
    return redirect(url_for('show_found'))

@app.route('/lost')
def show_lost():
    return render_template('lost.html', lost_items=lost_items)

@app.route('/found')
def show_found():
    return render_template('found.html', found_items=found_items)

if __name__ == '__main__':
    app.run(debug=True)
