# Product Overview

This is an AI Detection API that provides machine learning-based detection of AI-generated content across multiple modalities:

- **Text Detection**: Uses the Desklib AI text detector model to identify AI-generated vs human-written text
- **Video Detection**: Implements two approaches for detecting AI-generated videos:
  - Face-based detection using FaceNet (InceptionResnetV1) 
  - Content-based detection using EfficientNet + GRU architecture
- **API Service**: Flask-based REST API with ngrok tunneling for public access

The system is designed to help identify synthetic/AI-generated content in text and video formats, useful for content verification and authenticity checking.