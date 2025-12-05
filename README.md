# bear-classifier

A lightweight deep learning application that identifies different types of bears from images using a fast.ai-trained vision model.

## Table of Contents

- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Deployment](#deployment)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Overview

Bear Classifier is a simple but effective image classification tool that detects and labels bear species from pictures. Trained using the fast.ai library on a curated dataset, the model predicts whether an image contains a **polar bear**, **brown bear**, **grizzly bear**, **black bear**, or **teddy bear**.

It includes a clean Gradio interface and is deployed on Hugging Face Spaces for instant access.

**Who it's for:** Students, ML beginners, researchers, and anyone exploring image classification or fast.ai workflows.

## Tech Stack

- **Model Training**: fast.ai, PyTorch  
- **Deployment**: Hugging Face Spaces  
- **UI**: Gradio  
- **Environment & Package Manager**: `uv`  
- **Language**: Python 3.x  

## Features

- **Multi-class Classification**: Identifies 5 bear categories  
- **Interactive Gradio UI**: Upload an image and view predictions instantly  
- **Pretrained Model**: Fast inference using `export.pkl`  
- **Example Predictions**: Confidence scores for each bear type  
- **Cloud Deployment**: Hosted on Hugging Face Spaces  

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/marvellousz/bear-classifier.git
cd bear-classifier
```

### 2. Create a virtual environment using uv

```bash
uv venv
```

### 3. Activate the environment

```bash
# macOS / Linux
source .venv/bin/activate

# Windows
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
uv pip install -r requirements.txt
```

### 5. Ensure model file exists

The file `export.pkl` should be in the project root.

If missing, download it from your Hugging Face Space or retrain using the notebook.

### 6. Run the application

```bash
uv run app.py
```

Visit **http://localhost:7860** to use the classifier.

## Usage

1. Upload an image of any bear or stuffed toy
2. The model processes the image using fast.ai's `vision_learner`
3. Predictions appear with confidence scores
4. You can also test it immediately via the Hugging Face hosted version

### Example Output

```
polar_bear:   96%
brown_bear:    2%
grizzly_bear:  1%
black_bear:    1%
teddy_bear:    0%
```

## Deployment

### Hugging Face Spaces (Recommended)

1. Create a new Space
2. Select **Python + Gradio** template
3. Upload:
   - `app.py`
   - `export.pkl`
   - `requirements.txt`
4. Deploy — Hugging Face automatically builds the environment

### Local Production Run

```bash
uv pip install -r requirements.txt
uv run app.py
```

## Contributing

Contributions are welcome! Feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m "Improve classifier model"`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is licensed under the MIT License – see the [LICENSE](LICENSE) file for details.

## Contact

- **Email**: pranavmurali024@gmail.com
- **GitHub**: [github.com/marvellousz/bear-classifier](https://github.com/marvellousz/bear-classifier)
- **Hugging Face Space**: [https://huggingface.co/spaces/marvellousz/bear-classifier](https://huggingface.co/spaces/marvellousz/bear-classifier)

---

Built with ❤️ using [fast.ai](https://www.fast.ai/)
