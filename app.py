# Flask backend to handle image upload
from flask import Flask, request, jsonify, render_template
from io import BytesIO
from PIL import Image
from fash.fash_fun3 import gpt4V_fashion_webapp
import os
import base64
import logging

# Configure logging for Azure diagnostics
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

# Ensure the upload folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.route('/')
def index():
    """Render the main index page"""
    logger.info('Request for index page received')
    return render_template('index.html')


def allowed_file(filename):
    """Check if file extension is allowed"""
    if not filename or '.' not in filename:
        return False
    return filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route('/upload', methods=['POST', 'GET'])
def upload_file():
    """Handle image upload and process with GPT-4V fashion analysis"""
    
    # Validate request has file
    if 'image' not in request.files:
        logger.warning('Upload request missing image file')
        return jsonify({'error': 'No file part'}), 400
    
    file = request.files['image']
    
    # Validate file is selected
    if file.filename == '':
        logger.warning('Attempted upload with empty filename')
        return jsonify({'error': 'No selected file'}), 400
    
    # Validate file type
    if not file or not allowed_file(file.filename):
        logger.warning(f'Invalid file type: {file.filename}')
        return jsonify({'error': 'Invalid file type. Allowed: png, jpg, jpeg, gif'}), 400
    
    try:
        logger.info(f'Processing image: {file.filename}')
        
        # Open image from uploaded file stream
        pil_image = Image.open(file.stream)
        
        # Convert to RGB and encode to base64
        buffered = BytesIO()
        pil_image = pil_image.convert("RGB")
        pil_image.save(buffered, format="JPEG")
        buffered.seek(0)
        
        base_64_encoded_image = base64.b64encode(buffered.getvalue()).decode("utf-8")
        buffered.close()
        
        # Call fashion analysis API
        logger.info('Calling GPT-4V fashion analysis')
        results = gpt4V_fashion_webapp(base_64_encoded_image)
        
        # Create data URI for frontend
        data_uri = f"data:image/jpeg;base64,{base_64_encoded_image}"
        
        logger.info(f'Successfully processed image: {file.filename}')
        return render_template('results.html', results=results, data_uri=data_uri)
    
    except Image.UnidentifiedImageError:
        logger.error(f'Invalid image file: {file.filename}')
        return jsonify({'error': 'File is not a valid image'}), 400
    
    except Exception as e:
        logger.error(f'Error processing image {file.filename}: {str(e)}', exc_info=True)
        return jsonify({'error': f'Failed to process image: {str(e)}'}), 500


@app.errorhandler(413)
def request_entity_too_large(error):
    """Handle file too large error"""
    logger.error(f'File upload exceeds maximum size of {MAX_FILE_SIZE} bytes')
    return jsonify({'error': f'File too large. Maximum size: {MAX_FILE_SIZE / (1024*1024):.0f}MB'}), 413


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))