# ♻️ Garbage Image Classification using Deep Learning

## 📌 Project Overview

This project is a Deep Learning–based image classification system that automatically classifies garbage into different categories such as plastic, paper, metal, glass, and organic waste.

The model is built using Transfer Learning with a pretrained Convolutional Neural Network to achieve high accuracy even with a limited dataset.

The goal of this project is to support smart waste management systems and promote environmental sustainability.

---

## 🧠 Model Architecture

This project uses:

- PyTorch – Deep learning framework
- ResNet-18 – Pretrained CNN model
- Transfer Learning approach
- Custom fully connected classification layer

### Why ResNet-18?

- Solves vanishing gradient problem
- Uses skip connections
- Performs well on image classification tasks
- Lightweight and efficient

---

## 📂 Dataset Structure

Dataset is loaded using:

```python
datasets.ImageFolder()
```

### Folder Format

```
Data/
 ├── plastic/
 ├── paper/
 ├── metal/
 ├── glass/
 └── organic/
```

Each folder represents one garbage category.

---

## ⚙️ Technologies Used

- Python 3.x
- PyTorch
- Torchvision
- NumPy
- Matplotlib
- Scikit-learn
- Streamlit (for deployment)

---

## 🔄 Data Preprocessing

- Resize images to 224x224
- Convert images to tensors
- Normalize using ImageNet mean & standard deviation
- Data augmentation:
  - Random Horizontal Flip
  - Random Rotation

---

## 🏋️ Training Pipeline

1. Load dataset
2. Split into 80% training and 20% testing
3. Create DataLoaders (batch size = 32)
4. Load pretrained ResNet-18 model
5. Replace final fully connected layer
6. Define:
   - Loss Function → CrossEntropyLoss
   - Optimizer → Adam
7. Train model for multiple epochs
8. Evaluate performance

---

## 📊 Model Performance

- Training Accuracy: ~90%+
- Test Accuracy: ~85–92%
- Evaluation Metrics:
  - Accuracy
  - F1 Score
  - Confusion Matrix

---

## 🌐 Web Application

A simple web interface is built using Streamlit.

### Features:

- Upload garbage image
- Predict category
- Display confidence score

### Run Web App

```bash
streamlit run app.py
```

---

## 🚀 How to Run the Project

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/garbage-classification.git
cd garbage-classification
```

### 2️⃣ Install Dependencies

```bash
pip install torch torchvision streamlit scikit-learn matplotlib
```

### 3️⃣ Train the Model

```bash
python train.py
```

### 4️⃣ Run the Application

```bash
streamlit run app.py
```

---

## 🔮 Future Improvements

- Add more waste categories
- Deploy to cloud (AWS/GCP)
- Use MobileNet for lightweight inference
- Real-time webcam classification
- Increase dataset size for better generalization

---

## 📚 Learning Outcomes

- CNN fundamentals
- Transfer Learning
- Vanishing Gradient problem understanding
- PyTorch training workflow
- Model evaluation metrics
- Streamlit deployment

---

## 👨‍💻 Author

Surya Kumar  
Deep Learning & Full Stack Developer
