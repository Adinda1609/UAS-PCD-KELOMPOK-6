from flask import Flask, request, jsonify
from flask_cors import CORS
import cv2
import numpy as np
from PIL import Image
import io
import base64

app = Flask(__name__)
CORS(app)

# ==================== FILTERING ====================
def mean_filtering(image, kernel_size=5):
    """Mean filtering"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    result = cv2.blur(gray, (kernel_size, kernel_size))
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

def median_filtering(image, kernel_size=5):
    """Median filtering"""
    # Safety check: kernel size must be odd for median blur
    if kernel_size % 2 == 0:
        kernel_size += 1
        
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    result = cv2.medianBlur(gray, kernel_size)
    return cv2.cvtColor(result, cv2.COLOR_GRAY2BGR)

# ==================== THRESHOLDING ====================
def manual_threshold(image, threshold_value):
    """Manual thresholding"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, threshold_value, 255, cv2.THRESH_BINARY)
    return thresh

def otsu_threshold(image):
    """Otsu's automatic thresholding"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
    return thresh, ret

# ==================== MORFOLOGI ====================
def dilate_image(image, kernel_size):
    """Morphological dilation"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 70, 255, 0)
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    result = cv2.dilate(thresh, kernel, iterations=1)
    return result

def erode_image(image, kernel_size):
    """Morphological erosion"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 70, 255, 0)
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    result = cv2.erode(thresh, kernel, iterations=1)
    return result

def close_image(image, kernel_size):
    """Morphological closing"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 70, 255, 0)
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    result = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)
    return result

def open_image(image, kernel_size):
    """Morphological opening"""
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    ret, thresh = cv2.threshold(gray, 70, 255, 0)
    kernel = np.ones((kernel_size, kernel_size), np.uint8)
    result = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)
    return result

# ==================== REGION FILLING ====================
def region_filling(image):
    """Region filling using floodFill"""
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image.copy()
    
    th, im_th = cv2.threshold(gray, 100, 255, cv2.THRESH_BINARY_INV)
    im_floodfill = im_th.copy()
    h, w = im_th.shape[:2]
    mask = np.zeros((h + 2, w + 2), np.uint8)
    cv2.floodFill(im_floodfill, mask, (0, 0), 255)
    im_floodfill_inv = cv2.bitwise_not(im_floodfill)
    im_out = gray | im_floodfill_inv
    
    return im_out

# ==================== RGB CHANNEL SPLIT ====================
def rgb_split(image, channel='all'):
    """Split RGB channels"""
    # Convert BGR to RGB
    rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    if channel == 'all':
        # Create 2x2 grid with R, G, B, and RGB Combined
        h, w = image.shape[:2]
        
        # Extract channels (grayscale version)
        dR = rgb[:,:,0]
        dG = rgb[:,:,1]
        dB = rgb[:,:,2]
        
        # Convert RGB to grayscale for display (all channels combined)
        rgb_gray = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY)
        
        # Create grid: Top = [R, G], Bottom = [B, RGB]
        top = np.hstack([dR, dG])
        bottom = np.hstack([dB, rgb_gray])
        grid = np.vstack([top, bottom])
        
        return grid
    elif channel == 'red':
        return rgb[:,:,0]
    elif channel == 'green':
        return rgb[:,:,1]
    elif channel == 'blue':
        return rgb[:,:,2]

# ==================== HELPER FUNCTIONS ====================
def decode_image(base64_string):
    """Decode base64 image to OpenCV format (supports TIF/TIFF)"""
    if ',' in base64_string:
        base64_string = base64_string.split(',')[1]
    
    img_data = base64.b64decode(base64_string)
    
    try:
        pil_img = Image.open(io.BytesIO(img_data))
        img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
        return img
    except:
        nparr = np.frombuffer(img_data, np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        return img

def encode_image(image):
    """Encode OpenCV image to base64"""
    _, buffer = cv2.imencode('.png', image)
    img_base64 = base64.b64encode(buffer).decode('utf-8')
    return f"data:image/png;base64,{img_base64}"

# ==================== API ENDPOINTS ====================
@app.route('/api/convert', methods=['POST'])
def convert():
    try:
        data = request.json
        image_data = data.get('image')
        method = data.get('method')
        params = data.get('params', {})
        
        print(f"Received method: {method}")
        print(f"Params: {params}")
        
        # Decode image
        img = decode_image(image_data)
        print(f"Image decoded: {img.shape}")
        
        result = None
        info = {}
        
        # Process based on method
        if method == 'mean_filter':
            kernel_size = int(params.get('kernel_size', 5))
            result = mean_filtering(img, kernel_size)
            info['method'] = f'Mean Filtering (kernel {kernel_size}×{kernel_size})'

        elif method == 'median_filter':
            kernel_size = int(params.get('kernel_size', 5))
            result = median_filtering(img, kernel_size)
            info['method'] = f'Median Filtering (kernel {kernel_size}×{kernel_size})'

        elif method == 'threshold_manual':
            threshold_value = int(params.get('threshold', 128))
            result = manual_threshold(img, threshold_value)
            info['method'] = f'Manual Threshold (t={threshold_value})'
            
        elif method == 'threshold_otsu':
            result, threshold_value = otsu_threshold(img)
            info['method'] = 'Otsu Threshold'
            info['threshold_value'] = float(threshold_value)
            
        elif method == 'dilate':
            kernel_size = int(params.get('kernel_size', 5))
            result = dilate_image(img, kernel_size)
            info['method'] = f'Dilation (kernel {kernel_size}×{kernel_size})'
            
        elif method == 'erode':
            kernel_size = int(params.get('kernel_size', 5))
            result = erode_image(img, kernel_size)
            info['method'] = f'Erosion (kernel {kernel_size}×{kernel_size})'

        elif method == 'closing':
            kernel_size = int(params.get('kernel_size', 5))
            result = close_image(img, kernel_size)
            info['method'] = f'Closing (kernel {kernel_size}×{kernel_size})'    

        elif method == 'opening':
            kernel_size = int(params.get('kernel_size', 5))
            result = open_image(img, kernel_size)
            info['method'] = f'Opening (kernel {kernel_size}×{kernel_size})'
            
        elif method == 'region_fill':
            result = region_filling(img)
            info['method'] = 'Region Filling'
            
        elif method == 'rgb_split':
            channel = params.get('channel', 'all')
            result = rgb_split(img, channel)
            channel_names = {
                'all': 'All Channels (Grid)',
                'red': 'Red Channel',
                'green': 'Green Channel',
                'blue': 'Blue Channel'
            }
            info['method'] = f'RGB Split - {channel_names.get(channel, "Unknown")}'
            
        else:
            return jsonify({'error': 'Invalid method'}), 400
        
        print(f"Processing complete: {result.shape}")
        
        # Encode original image
        original_base64 = encode_image(img)
        print("Original encoded")
        
        # Encode result
        result_base64 = encode_image(result)
        print("Result encoded")
        
        return jsonify({
            'success': True,
            'original': original_base64,
            'result': result_base64,
            'info': info
        })
        
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@app.route('/api/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})


# ==================== HISTORY MANAGEMENT ====================
history_data = []

@app.route('/api/history', methods=['GET'])
def get_history():
    return jsonify({'history': history_data})

@app.route('/api/history', methods=['POST'])
def save_history():
    try:
        data = request.json
        history_item = {
            'timestamp': data.get('timestamp'),
            'method': data.get('method'),
            'original': data.get('original'),
            'result': data.get('result'),
            'params': data.get('params', {})
        }
        history_data.append(history_item)
        
        # Keep only last 20 items
        if len(history_data) > 20:
            history_data.pop(0)
        
        return jsonify({'success': True})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/history/<int:index>', methods=['DELETE'])
def delete_history(index):
    try:
        if 0 <= index < len(history_data):
            history_data.pop(index)
            return jsonify({'success': True})
        return jsonify({'error': 'Invalid index'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)