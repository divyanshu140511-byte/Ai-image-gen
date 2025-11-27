from flask import Flask, render_template, request, send_from_directory, jsonify
import os
from utils.image_generator import generate_image
from utils.watermark import add_watermark
from utils.ethics import check_content, user_agreement_required
import json

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/generated_images'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        prompt = request.form.get('prompt')
        negative_prompt = request.form.get('negative_prompt', '')
        steps = int(request.form.get('steps', 20))
        guidance_scale = float(request.form.get('guidance_scale', 7.5))
        width = int(request.form.get('width', 1024))
        height = int(request.form.get('height', 1024))
        model = request.form.get('model', 'stabilityai/stable-diffusion-xl-base-1.0')

        # Ethics check
        if not check_content(prompt + negative_prompt):
            return jsonify({'error': 'Content violates ethical guidelines.'}), 400

        # Generate image
        image = generate_image(prompt, negative_prompt, steps, guidance_scale, width, height, model)

        # Add watermark
        image = add_watermark(image)

        # Save image and metadata
        filename = f"{len(os.listdir(app.config['UPLOAD_FOLDER'])) + 1}.png"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        image.save(filepath)

        metadata = {
            'prompt': prompt,
            'negative_prompt': negative_prompt,
            'steps': steps,
            'guidance_scale': guidance_scale,
            'width': width,
            'height': height,
            'model': model
        }
        with open(filepath.replace('.png', '.json'), 'w') as f:
            json.dump(metadata, f)

        return jsonify({'image_url': f'/static/generated_images/{filename}', 'metadata': metadata})

    return render_template('index.html')

@app.route('/static/generated_images/<filename>')
def get_image(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)
