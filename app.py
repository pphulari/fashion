# Flask backend to handle image upload
from datetime import datetime
from flask import Flask, request, jsonify, render_template, request, redirect, url_for, send_from_directory
from io import BytesIO
from PIL import Image
from fash.fash_fun3 import gpt4V_fashion_webapp
import os
import base64

app = Flask(__name__)

# Configure upload folder and allowed extensions
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def index():
   print('Request for index page received')
   return render_template('index.html') 

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

@app.route('/upload', methods=['POST','GET'])
def upload_file():
    if 'image' not in request.files:
        return jsonify({'error': 'No file part'}), 400
    file = request.files['image']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    if file and allowed_file(file.filename):        
        #filepath = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
        #file.save(filepath)
        # pil_image = Image.open(file.stream)
        # #pil_image = Image.open(filepath)
        
        # # Encoded PIL image
        # buffered = BytesIO()
        # pil_image = pil_image.convert("RGB")
        # pil_image.save(buffered, format="JPEG")
        # base_64_encoded_image = base64.b64encode(buffered.getvalue()).decode("utf-8")
        ###################################################################################
        
        # Folder inside /tmp
        output_folder = "/tmp/output_images"
    
        # Create directory if not exists
        os.makedirs(output_folder, exist_ok=True)

        file_path = os.path.join(output_folder, file.filename)
        
        pil_image = Image.open(file_path)

        # Convert and save
        pil_image = pil_image.convert("RGB")
        pil_image.save(file_path, format="JPEG")
        with open(file_path, "rb") as img_file:
            base_64_encoded_image = base64.b64encode(img_file.read()).decode("utf-8")
             
        
        ########################################################################################
        
        
        results = gpt4V_fashion_webapp(base_64_encoded_image)
        data_uri = f"data:image/jpeg;base64,{base_64_encoded_image}"       
        return render_template('results.html', results = results, data_uri = data_uri )   
        
    else:
        return jsonify({'error': 'Invalid file type'}), 400

if __name__ == '__main__':
    app.run(debug=True)
