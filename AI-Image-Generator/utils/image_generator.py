from diffusers import StableDiffusionXLPipeline, StableDiffusionPipeline
import torch

def generate_image(prompt, negative_prompt, steps, guidance_scale, width, height, model):
    """
    Generate an image using Stable Diffusion models.

    Args:
        prompt (str): The main prompt for image generation.
        negative_prompt (str): The negative prompt to avoid certain elements.
        steps (int): Number of inference steps.
        guidance_scale (float): Guidance scale for classifier-free guidance.
        width (int): Width of the generated image.
        height (int): Height of the generated image.
        model (str): Model identifier (e.g., 'stabilityai/stable-diffusion-xl-base-1.0').

    Returns:
        PIL.Image: The generated image.
    """
    if 'xl' in model.lower():
        pipe = StableDiffusionXLPipeline.from_pretrained(model, torch_dtype=torch.float16)
    else:
        pipe = StableDiffusionPipeline.from_pretrained(model, torch_dtype=torch.float16)

    device = "cuda" if torch.cuda.is_available() else "cpu"
    pipe.to(device)

    image = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        num_inference_steps=steps,
        guidance_scale=guidance_scale,
        width=width,
        height=height
    ).images[0]

    return image
