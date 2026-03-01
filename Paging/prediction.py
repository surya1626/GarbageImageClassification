import streamlit as st
import torch
import torch.nn as nn
from torchvision import models, transforms
from PIL import Image
import numpy as np


MODEL_PATH = "best_model_resnet50.pth" 
DEVICE = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

CLASSES = ['cardboard', 'glass', 'metal', 'paper', 'plastic', 'trash']

def load_model(model_path):
    model = models.resnet50(weights=models.ResNet50_Weights.DEFAULT)
    model.fc = nn.Sequential(
        nn.Linear(model.fc.in_features, 256),
        nn.ReLU(),
        nn.Dropout(0.5),
        nn.Linear(256, len(CLASSES)),
        nn.Softmax(dim=1)
    )
    model.load_state_dict(torch.load(model_path, map_location=DEVICE))
    model.to(DEVICE)
    model.eval()
    return model

def app():

    st.set_page_config(
        page_title="RecycleVision",
        page_icon="♻️",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("♻️ RecycleVision - Garbage Image Classification")
    st.markdown("### Classifies the Garbage Products.")
    
    model = load_model(MODEL_PATH)

    uploaded_file = st.file_uploader("Upload a garbage image", type=["jpg","jpeg","png"])

    if uploaded_file:
        image = Image.open(uploaded_file).convert('RGB')
        st.image(image, caption='Uploaded Image', width=300)
        
        transform = transforms.Compose([
            transforms.Resize((224,224)),
            transforms.ToTensor()
        ])
        img_tensor = transform(image).unsqueeze(0).to(DEVICE)
        with torch.no_grad():
            outputs = model(img_tensor)
            probs, preds = torch.topk(outputs, 3)  # top-3 predictions
            probs = probs.cpu().numpy()[0]
            preds = preds.cpu().numpy()[0]
            
        st.subheader("Predictions (Top 3)")
        for i in range(3):
            st.write(f"{i+1}. {CLASSES[preds[i]]} - Confidence: {probs[i]*100:.2f}%")