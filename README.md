# Image Captioning Demo

A simple web application that generates image captions using Gradio for the web interface, Hugging Face Transformers for the image-to-text model, and PyTorch for the neural network backend.

## Features

- **Easy-to-use web interface** - Upload images through a clean, intuitive Gradio interface
- **AI-powered captioning** - Uses Salesforce's BLIP (Bootstrapping Language-Image Pre-training) model
- **Real-time processing** - Get captions instantly after uploading an image
- **No setup required** - Just run the script and open your browser

## Requirements

- Python 3.12 or higher
- Dependencies managed via `uv`

## Installation

```bash
# Clone the repository
git clone git@github.com:rguilmain/image-caption-demo.git
cd image-caption-demo

# Install dependencies
uv sync
```

## Usage

1. **Run the application:**
   ```bash
   uv run python main.py
   ```

2. **Open your browser** and navigate to the URL shown in the terminal (typically `http://127.0.0.1:7860`)

3. **Upload an image** using the interface and click submit to get a caption

## Model Information

- **Model**: Salesforce/blip-image-captioning-base
- **Task**: Image-to-text generation
- **Framework**: PyTorch + Transformers

The BLIP model is designed to understand visual content and generate natural language descriptions, making it perfect for automatic image captioning tasks.

## Contributing

Feel free to fork this project and submit pull requests for any improvements!

## License

This project is open source. Please check the individual model licenses for the pre-trained models used.
