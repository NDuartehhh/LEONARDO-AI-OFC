from flask import Blueprint, request, jsonify
import time
import random
from datetime import datetime

leonardo_bp = Blueprint('leonardo', __name__)

# Mock image URLs from Unsplash
MOCK_IMAGES = [
    'https://images.unsplash.com/photo-1518709268805-4e9042af2176?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1f?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1518709268805-4e9042af2176?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1519904981063-b0cf448d479e?w=400&h=600&fit=crop',
    'https://images.unsplash.com/photo-1480714378408-67cf0d13bc1f?w=400&h=600&fit=crop'
]

# Mock models
MODELS = [
    {
        'id': 'lucid_origin',
        'name': 'Lucid Origin',
        'description': '1.0 • 0.8 • 0.8 • 1.1',
        'icon': 'LO',
        'gradient': 'from-orange-400 to-pink-500'
    },
    {
        'id': 'phoenix',
        'name': 'Phoenix',
        'description': '1.2 • 0.9 • 0.7 • 1.0',
        'icon': 'PH',
        'gradient': 'from-red-400 to-yellow-500'
    },
    {
        'id': 'dreamshaper',
        'name': 'DreamShaper',
        'description': '1.1 • 0.8 • 0.9 • 1.2',
        'icon': 'DS',
        'gradient': 'from-blue-400 to-purple-500'
    }
]

@leonardo_bp.route('/generate', methods=['POST'])
def generate_images():
    data = request.get_json()
    
    prompt = data.get('prompt', '')
    num_images = data.get('num_images', 1)
    model = data.get('model', 'lucid_origin')
    style = data.get('style', 'Dynamic')
    dimensions = data.get('dimensions', '2:3')
    generation_mode = data.get('generation_mode', 'Fast')
    
    # Simulate generation delay
    delay = 2 if generation_mode == 'Fast' else 5
    time.sleep(delay)
    
    # Generate mock images
    generated_images = []
    for i in range(num_images):
        image_data = {
            'id': int(time.time() * 1000) + i,
            'url': random.choice(MOCK_IMAGES),
            'prompt': prompt,
            'model': model,
            'style': style,
            'dimensions': dimensions,
            'liked': False,
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'relative_time': 'Just now'
        }
        generated_images.append(image_data)
    
    # Calculate token cost
    base_cost = 66
    if generation_mode == 'Ultra':
        base_cost *= 1.5
    if dimensions == '16:9':
        base_cost *= 1.2
    
    tokens_used = int(base_cost * num_images)
    
    return jsonify({
        'success': True,
        'images': generated_images,
        'tokens_used': tokens_used,
        'generation_time': delay
    })

@leonardo_bp.route('/models', methods=['GET'])
def get_models():
    return jsonify({
        'success': True,
        'models': MODELS
    })

@leonardo_bp.route('/enhance-prompt', methods=['POST'])
def enhance_prompt():
    data = request.get_json()
    original_prompt = data.get('prompt', '')
    
    # Mock prompt enhancement
    enhanced_prompts = {
        'cat': 'A beautiful, fluffy cat with bright eyes, sitting gracefully in natural lighting, high quality, detailed fur texture',
        'city': 'A stunning futuristic cityscape at golden hour, with towering skyscrapers, neon lights, and flying vehicles, cinematic composition, ultra-detailed',
        'landscape': 'A breathtaking natural landscape with rolling hills, dramatic clouds, and perfect lighting, professional photography, high resolution'
    }
    
    enhanced = enhanced_prompts.get(original_prompt.lower(), 
                                   f"{original_prompt}, highly detailed, professional quality, cinematic lighting, ultra-realistic")
    
    return jsonify({
        'success': True,
        'original_prompt': original_prompt,
        'enhanced_prompt': enhanced
    })

@leonardo_bp.route('/user/tokens', methods=['GET'])
def get_user_tokens():
    return jsonify({
        'success': True,
        'tokens_remaining': 150,
        'tokens_total': 150,
        'plan': 'free',
        'reset_time': '24 hours'
    })

@leonardo_bp.route('/user/tokens', methods=['POST'])
def update_tokens():
    data = request.get_json()
    tokens_used = data.get('tokens_used', 0)
    
    # Mock token deduction
    remaining_tokens = max(0, 150 - tokens_used)
    
    return jsonify({
        'success': True,
        'tokens_remaining': remaining_tokens,
        'tokens_used': tokens_used
    })

@leonardo_bp.route('/collections', methods=['GET'])
def get_collections():
    return jsonify({
        'success': True,
        'collections': [
            {'id': 1, 'name': 'New', 'count': 0},
            {'id': 2, 'name': 'Favorites', 'count': 3},
            {'id': 3, 'name': 'Landscapes', 'count': 12},
            {'id': 4, 'name': 'Portraits', 'count': 8}
        ]
    })

@leonardo_bp.route('/images/<int:image_id>/like', methods=['POST'])
def toggle_like(image_id):
    # Mock like toggle
    return jsonify({
        'success': True,
        'image_id': image_id,
        'liked': True
    })

@leonardo_bp.route('/images/<int:image_id>/download', methods=['GET'])
def download_image(image_id):
    # Mock download
    return jsonify({
        'success': True,
        'download_url': f'https://example.com/download/{image_id}',
        'filename': f'leonardo_ai_image_{image_id}.png'
    })

