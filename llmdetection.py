# ===============================
# AI Detection API (Fixed Version)
# ===============================

from flask import Flask, request, jsonify
from pyngrok import ngrok
import torch
import cv2
import numpy as np
from torchvision import transforms
import torchvision.transforms as T
from facenet_pytorch import InceptionResnetV1
from transformers import AutoTokenizer, AutoConfig, AutoModel, PreTrainedModel
from torch import nn
from tqdm import tqdm
import matplotlib.pyplot as plt

# ===============================
# Flask App Setup
# ===============================

app = Flask(__name__)
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ===============================
# Face Detection (Facenet)
# ===============================

model_facenet = InceptionResnetV1(pretrained='vggface2').eval().to(device)

def extract_frames(video_path, max_frames=100):
    vidcap = cv2.VideoCapture(video_path)
    frames = []
    success, frame = vidcap.read()
    count = 0
    while success and count < max_frames:
        frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        frames.append(frame_rgb)
        success, frame = vidcap.read()
        count += 1
    vidcap.release()
    return frames

transform_face = transforms.Compose([
    transforms.ToPILImage(),
    transforms.Resize((160, 160)),
    transforms.ToTensor(),
    transforms.Normalize([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
])

def frame_fake_score(feature):
    avg_real_feature = torch.ones_like(feature) * 0.5
    return torch.norm(feature - avg_real_feature).item()

def detect_ai_generated_video_facenet(video_path, threshold=10.0):
    frames = extract_frames(video_path)
    scores = []
    for frame in frames:
        input_tensor = transform_face(frame).unsqueeze(0).to(device)
        with torch.no_grad():
            feature = model_facenet(input_tensor)
        score = frame_fake_score(feature)
        scores.append(score)
    avg_score = np.mean(scores)
    return {"average_score": float(avg_score), "is_ai_generated": bool(avg_score > threshold)}


# ===============================
# Video Detection (EfficientNet + GRU)
# ===============================

from torchvision.models import efficientnet_b0, EfficientNet_B0_Weights

class VideoAIDetector(nn.Module):
    def __init__(self, cnn_out_dim=1280, rnn_hidden_dim=256, num_layers=1):
        super().__init__()
        weights = EfficientNet_B0_Weights.DEFAULT
        self.feature_extractor = efficientnet_b0(weights=weights)
        self.feature_extractor.classifier = nn.Identity()
        self.rnn = nn.GRU(cnn_out_dim, rnn_hidden_dim, num_layers, batch_first=True)
        self.fc = nn.Linear(rnn_hidden_dim, 1)

    def forward(self, x):
        batch_size, seq_len, C, H, W = x.size()
        feats = []
        with torch.no_grad():
            for i in range(seq_len):
                feat = self.feature_extractor(x[:, i])
                if feat.ndim > 2:
                    avg_feat = torch.nn.functional.adaptive_avg_pool2d(feat, (1, 1)).reshape(batch_size, -1)
                else:
                    avg_feat = feat
                feats.append(avg_feat)
        feats_seq = torch.stack(feats, dim=1)
        out, _ = self.rnn(feats_seq)
        logits = self.fc(out[:, -1, :])
        return torch.sigmoid(logits)

def preprocess_frames(frames):
    preprocess = T.Compose([
        T.ToPILImage(),
        T.Resize((224, 224)),
        T.ToTensor(),
        T.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])
    return torch.stack([preprocess(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)) for frame in frames])

def load_video_frames(video_path, num_frames=30):
    cap = cv2.VideoCapture(video_path)
    frames, total_frames = [], int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    if total_frames == 0:
        return []
    interval = max(1, total_frames // num_frames)
    idx = 0
    while len(frames) < num_frames and cap.isOpened():
        cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
        ret, frame = cap.read()
        if not ret:
            break
        frames.append(frame)
        idx += interval
    cap.release()
    return frames

video_model = VideoAIDetector().to(device).eval()

def detect_ai_video_efficientnet(video_path):
    frames = load_video_frames(video_path, num_frames=30)
    if not frames:
        return {"error": "No frames found"}
    frames_tensor = preprocess_frames(frames).unsqueeze(0).to(device)
    with torch.no_grad():
        output = video_model(frames_tensor)
    label = "AI-generated" if output.item() > 0.5 else "Human-made"
    return {"prediction": label, "confidence": float(output.item())}


# ===============================
# Image Detection (FaceNet-based)
# ===============================

def detect_ai_generated_image(image_path, threshold=10.0):
    """Detect AI-generated images using FaceNet feature analysis"""
    try:
        # Load and preprocess image
        image = cv2.imread(image_path)
        if image is None:
            return {"error": "Could not load image"}
        
        image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
        input_tensor = transform_face(image_rgb).unsqueeze(0).to(device)
        
        # Extract features using FaceNet
        with torch.no_grad():
            feature = model_facenet(input_tensor)
        
        # Calculate fake score
        score = frame_fake_score(feature)
        is_ai_generated = score > threshold
        
        return {
            "fake_score": float(score),
            "is_ai_generated": bool(is_ai_generated),
            "threshold": threshold
        }
    except Exception as e:
        return {"error": str(e)}

# ===============================
# Text Detection (Desklib Model)
# ===============================

class DesklibAIDetectionModel(PreTrainedModel):
    config_class = AutoConfig
    def __init__(self, config):
        super().__init__(config)
        self.model = AutoModel.from_config(config)
        self.classifier = nn.Linear(config.hidden_size, 1)
        self.init_weights()
    def forward(self, input_ids, attention_mask=None):
        outputs = self.model(input_ids, attention_mask=attention_mask)
        last_hidden_state = outputs[0]
        input_mask_expanded = attention_mask.unsqueeze(-1).expand(last_hidden_state.size()).float()
        sum_embeddings = torch.sum(last_hidden_state * input_mask_expanded, dim=1)
        sum_mask = torch.clamp(input_mask_expanded.sum(dim=1), min=1e-9)
        pooled_output = sum_embeddings / sum_mask
        logits = self.classifier(pooled_output)
        return {"logits": logits}

text_tokenizer = AutoTokenizer.from_pretrained("desklib/ai-text-detector-v1.01")
text_config = AutoConfig.from_pretrained("desklib/ai-text-detector-v1.01")
text_model = DesklibAIDetectionModel.from_pretrained("desklib/ai-text-detector-v1.01").to(device).eval()

def detect_text_ai(text, threshold=0.5):
    encoded = text_tokenizer(text, padding='max_length', truncation=True, max_length=512, return_tensors='pt')
    input_ids = encoded['input_ids'].to(device)
    attention_mask = encoded['attention_mask'].to(device)
    with torch.no_grad():
        outputs = text_model(input_ids=input_ids, attention_mask=attention_mask)
        prob = torch.sigmoid(outputs["logits"]).item()
    label = "AI-generated" if prob >= threshold else "Human-written"
    return {"label": label, "probability": float(prob)}


# ===============================
# API Routes
# ===============================

@app.route('/')
def home():
    return jsonify({
        "message": "AI Detection API is running",
        "available_endpoints": ["/detect_face", "/detect_video", "/detect_image", "/detect_text"]
    })

@app.route('/detect_face', methods=['POST'])
def detect_face():
    file = request.files['video']
    file_path = "temp_face.mp4"
    file.save(file_path)
    result = detect_ai_generated_video_facenet(file_path)
    return jsonify(result)

@app.route('/detect_video', methods=['POST'])
def detect_video():
    file = request.files['video']
    file_path = "temp_video.mp4"
    file.save(file_path)
    result = detect_ai_video_efficientnet(file_path)
    return jsonify(result)

@app.route('/detect_image', methods=['POST'])
def detect_image():
    file = request.files['image']
    file_path = "temp_image.jpg"
    file.save(file_path)
    result = detect_ai_generated_image(file_path)
    return jsonify(result)

@app.route('/detect_text', methods=['POST'])
def detect_text():
    data = request.get_json()
    text = data.get('text', '')
    result = detect_text_ai(text)
    return jsonify(result)


# ===============================
# Start Server + Ngrok Tunnel
# ===============================

if __name__ == '__main__':
    port = 5000
    
    # Try to start ngrok tunnel (optional)
    try:
        public_url = ngrok.connect(port)
        print(f"\n🚀 Public URL: {public_url}")
    except Exception as e:
        print(f"\n⚠️  Ngrok tunnel failed: {e}")
        print("Running without public tunnel...")
    
    print(f"🌐 Localhost: http://127.0.0.1:{port}")
    print("\nAvailable endpoints:")
    print("- POST /detect_face - Upload video for face-based AI detection")
    print("- POST /detect_video - Upload video for EfficientNet-based AI detection")
    print("- POST /detect_image - Upload image for AI-generated image detection")
    print("- POST /detect_text - Send JSON with 'text' field for text AI detection")
    
    app.run(host='127.0.0.1', port=port, debug=True)