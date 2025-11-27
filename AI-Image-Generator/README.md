# AI-Powered Text-to-Image Generator (Open Source)

This project is an open-source text-to-image generator built using Stable Diffusion models and Hugging Face Diffusers.  
It converts user prompts into high‑quality images, includes adjustable generation parameters, ethical filtering, watermarking, and auto metadata saving.

## 🚀 Features
- Text‑to‑image generation (Stable Diffusion v1.5 & SDXL)
- Adjustable steps, guidance scale, width, height
- Negative prompts support
- Flask web interface
- Ethical content filter
- AI‑Generated watermark
- Metadata JSON storage
- GPU/CPU fallback compatible

## 📦 Installation
```bash
conda create -n image-gen python=3.10 -y
conda activate image-gen
pip install -r requirements.txt
```

## ▶ Run App
```bash
python app.py
```
Visit: **http://127.0.0.1:5000**

## 🔧 Models
- stabilityai/stable-diffusion-xl-base-1.0  
- runwayml/stable-diffusion-v1-5  
(models download automatically)

## 🛡 Ethical Use
- Filtering of harmful, explicit, violent, hateful prompts
- Watermark added to all generated images
- For responsible AI use only

## 🖼 Example Prompts
- A futuristic cyberpunk city glowing with neon lights, highly detailed  
- Portrait of a robot in Van Gogh style  
- Hyper‑realistic mountain landscape at sunrise  


