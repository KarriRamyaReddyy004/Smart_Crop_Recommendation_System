# 🌱 Smart Crop Recommendation System

### AI-Powered Crop Prediction Using Machine Learning

An intelligent crop recommendation application that helps farmers select suitable crops based on soil nutrients and environmental conditions. The system analyzes agricultural parameters and provides crop predictions along with useful crop-specific information.

---

## 📌 About the Project

Choosing the right crop is important for better agricultural productivity. This project uses Machine Learning algorithms to analyze soil and weather-related parameters and recommend suitable crops.

The application also provides the Top 3 crop recommendations with confidence scores, crop images, water requirements, and growing seasons through an interactive web interface.

## ✨ Key Features

- 🌾 **Crop Prediction:** Recommends suitable crops based on agricultural parameters.
- 🥇 **Top-3 Recommendations:** Displays three crop suggestions with confidence scores.
- 🌱 **Crop Information:** Provides crop details, water requirements, and growing seasons.
- 📊 **Model Comparison:** Compares multiple Machine Learning algorithms.
- 📈 **Feature Importance:** Identifies important factors influencing crop predictions.
- 🖥️ **Interactive Interface:** User-friendly application built using Streamlit.
- 💾 **Model Saving:** Saves the trained model using Joblib.

## 🧰 Tools & Technologies

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Machine Learning | Scikit-learn |
| ML Algorithms | Random Forest, Decision Tree, KNN |
| Data Processing | Pandas, NumPy |
| Visualization | Matplotlib |
| Web Application | Streamlit |
| Model Persistence | Joblib |
| Version Control | Git, GitHub |

## 📊 Dataset Information

The project uses the Crop Recommendation Dataset.

**Input Features:**
- Nitrogen (N)
- Phosphorus (P)
- Potassium (K)
- Temperature
- Humidity
- pH Value
- Rainfall

**Dataset Overview:**

- Total Records: 2,200
- Input Features: 7
- Crop Categories: 22
- Target Variable: Crop Label

## 🤖 Machine Learning Models

Three Machine Learning algorithms were evaluated:

| Algorithm | Accuracy |
|---|---:|
| Random Forest | 99.3% |
| Decision Tree | 98.6% |
| K-Nearest Neighbors | 97.0% |

**Final Model:** Random Forest Classifier was selected based on its performance.

## 📈 Feature Importance

The Random Forest model identifies the following influential features:

1. Rainfall
2. Humidity
3. Potassium (K)
4. Phosphorus (P)
5. Nitrogen (N)
6. Temperature
7. pH

## 🌿 Sample Prediction

**Example Crop Recommendations:**

| Rank | Crop | Confidence |
|---|---|---:|
| 1 | Muskmelon | 100% |
| 2 | Apple | 0% |
| 3 | Blackgram | 0% |

**Crop Information:**
- Water Requirement: Medium
- Growing Season: Summer

## 📂 Project Structure

```text
Smart_Crop_Recommendation_System/
│
├── .streamlit/
│   └── config.toml
│
├── images/
│
├── app.py
├── crop_info.py
├── train_model.py
├── Crop_recommendation.csv
├── model.pkl
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation & Setup

**1. Clone the repository**

```bash
git clone https://github.com/KarriRamyaReddyy004/Smart_Crop_Recommendation_System.git
```

**2. Navigate to the project directory**

```bash
cd Smart_Crop_Recommendation_System
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the application**

```bash
python -m streamlit run app.py
```

The application will open in your web browser.

## 🚀 Future Improvements

- Fertilizer recommendation system
- Soil health analysis
- Weather API integration
- Crop disease prediction
- Deployment on Streamlit Cloud
- Mobile-friendly interface

## 📌 Project Results

- Achieved 99.3% accuracy with the Random Forest model.
- Implemented Top-3 crop recommendations.
- Developed an interactive crop prediction application.
- Integrated crop-specific information and images.
- Saved the trained model using Joblib.

## 👩‍💻 Author

**Karri Ramya Reddy**

- GitHub: [KarriRamyaReddyy004](https://github.com/KarriRamyaReddyy004)
- LinkedIn: [Ramya Reddy Karri](https://www.linkedin.com/in/ramya-reddy-karri-1a95a4328)

---

⭐ If you find this project useful, consider giving it a star!