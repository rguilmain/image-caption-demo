"""
A simple Gradio app that uses a pretrained image-to-text model to caption images.
"""

import gradio as gr
from transformers import pipeline

# Load a pretrained image-to-text model (e.g., BLIP, OFA, or similar)
captioner = pipeline("image-to-text", model="Salesforce/blip-image-captioning-base")


def generate_caption(image):
    # Use the pipeline to caption the image
    result = captioner(image)
    return result[0]["generated_text"]


def main():
    # Gradio interface: expect image input, output is generated text
    demo = gr.Interface(
        fn=generate_caption,
        inputs=gr.Image(type="pil"),
        outputs="text",
        title="Image Captioning Demo",
    )
    demo.launch()


if __name__ == "__main__":
    main()
