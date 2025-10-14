# Project Structure

## Root Files
- `llmdetection.py` - Main Flask API server with all detection models and endpoints
- `requirements.txt` - Python dependencies specification
- `test.py` - GPU availability and PyTorch device testing
- `testllm.py` - Comprehensive API endpoint testing (requires sample video file)
- `test_text_only.py` - Simple text detection endpoint testing

## Code Organization

### Main Application (`llmdetection.py`)
The monolithic structure contains:
- **Flask App Setup** - Server configuration and device detection
- **Face Detection Module** - FaceNet-based video analysis functions
- **Video Detection Module** - EfficientNet+GRU model and preprocessing
- **Text Detection Module** - Desklib transformer model integration
- **API Routes** - REST endpoints for each detection type
- **Server Startup** - Ngrok tunnel setup and Flask server launch

### Testing Files
- `test.py` - Hardware capability verification
- `testllm.py` - Full API integration testing
- `test_text_only.py` - Minimal text endpoint testing

## Temporary Files
The application creates temporary files during operation:
- `temp_face.mp4` - Uploaded videos for face detection
- `temp_video.mp4` - Uploaded videos for content detection

## Configuration
- `.kiro/` - Kiro IDE configuration and steering rules
- No external config files - all settings are hardcoded in main application