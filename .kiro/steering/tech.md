# Technology Stack

## Core Framework
- **Flask**: Web API framework for REST endpoints
- **PyTorch**: Deep learning framework for model inference
- **Transformers**: Hugging Face library for text detection models

## Machine Learning Models
- **FaceNet (InceptionResnetV1)**: Face-based video detection using VGGFace2 pretrained weights
- **EfficientNet-B0 + GRU**: Video content analysis with CNN feature extraction and RNN temporal modeling
- **Desklib AI Text Detector**: Pretrained transformer model for text authenticity detection

## Key Dependencies
- `torch>=2.6.0` - Core ML framework
- `transformers>=4.37.0` - Text model handling
- `facenet-pytorch==2.5.3` - Face detection models
- `opencv-python>=4.9.0.80` - Video processing
- `flask==3.0.0` - Web API
- `pyngrok==7.0.5` - Public tunnel creation

## Common Commands

### Setup
```bash
pip install -r requirements.txt
```

### Run API Server
```bash
python llmdetection.py
```

### Test Endpoints
```bash
# Test text detection only
python test_text_only.py

# Test all endpoints (requires sample video)
python testllm.py

# Check GPU availability
python test.py
```

## Hardware Requirements
- CUDA-compatible GPU recommended for optimal performance
- Fallback to CPU if GPU unavailable
- Sufficient RAM for loading multiple ML models simultaneously