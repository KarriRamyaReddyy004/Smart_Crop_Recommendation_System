# 🌱 Smart Crop Recommendation System

An intelligent Machine Learning-based crop recommendation system that helps farmers identify the most suitable crop based on soil nutrients and environmental conditions.

The system analyzes Nitrogen (N), Phosphorus (P), Potassium (K), temperature, humidity, pH, and rainfall data to provide accurate crop recommendations along with crop-specific information and images.

---

## 🚀 Features

- Predicts the most suitable crop using Machine Learning
- Provides Top-3 crop recommendations with confidence scores
- Displays crop-specific details such as:
  - Water requirement
  - Growing season
  - Crop image
- Compares multiple ML models:
  - Random Forest
  - Decision Tree
  - K-Nearest Neighbors (KNN)
- Feature importance analysis
- Interactive Streamlit web application
- Model persistence using Joblib

---

## 🛠️ Technologies Used

### Programming Language
- Python

### Machine Learning
- Scikit-learn
- Random Forest Classifier
- Decision Tree Classifier
- K-Nearest Neighbors (KNN)

### Data Analysis
- Pandas
- NumPy

### Visualization
- Matplotlib

### Deployment & UI
- Streamlit

### Version Control
- Git
- GitHub

---

## 📊 Dataset

The project uses the Crop Recommendation Dataset containing:

- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH
- Rainfall

Target Variable:

- Crop Label (22 Crop Categories)

Dataset Size:

- 2200 Records
- 7 Features
- 22 Crop Classes

---

## 🤖 Machine Learning Models

| Model | Accuracy |
|---------|---------|
| Random Forest | 99.3% |
| Decision Tree | 98.6% |
| KNN | 97.0% |

Random Forest achieved the highest accuracy and was selected as the final model.

---

## 📈 Feature Importance

The most influential features identified by the Random Forest model are:

1. Rainfall
2. Humidity
3. Potassium (K)
4. Phosphorus (P)
5. Nitrogen (N)
6. Temperature
7. pH

---

## 🏆 Sample Output

Top Crop Recommendations:

1. MUSKMELON – 100%
2. APPLE – 0%
3. BLACKGRAM – 0%

Crop Details:

- Water Need: Medium
- Season: Summer

---

## 📂 Project Structure

```text
SmartCropProject/
│
├── app.py
├── train_model.py
├── crop_info.py
├── model.pkl
├── Crop_recommendation.csv
│
├── images/
│   ├── rice.jpeg
│   ├── muskmelon.jpeg
│   ├── maize.jpeg
│   └── ...
│
├── README.md
└── requirements.txt
```

---

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Hansika-Kommina/SmartCropProject.git
```

Move into the project directory:

```bash
cd SmartCropProject
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
python -m streamlit run app.py
```

The application will open automatically in your browser.

---

## 🎯 Future Enhancements

- Fertilizer recommendation system
- Soil health analysis
- Weather API integration
- Disease prediction for crops
- Deployment on Streamlit Cloud
- Mobile-friendly interface

---

## 👩‍💻 Author

**Kommina Hansika**

- LinkedIn: https://www.linkedin.com/in/hansika-kommina-a5b203330/
- GitHub: https://github.com/Hansika-Kommina

---

## ⭐ Results

- Achieved 99.3% prediction accuracy
- Generated Top-3 crop recommendations
- Built an interactive farmer-friendly interface
- Integrated crop information and image display
- Successfully saved and deployed trained model using Joblib and Streamlit
