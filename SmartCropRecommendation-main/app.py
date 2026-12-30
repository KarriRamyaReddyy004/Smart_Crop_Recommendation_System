import streamlit as st
import joblib
import pandas as pd

from crop_info import crop_info

# ==================================
# PAGE CONFIG
# ==================================

st.set_page_config(
    page_title="Smart Crop Recommendation",
    page_icon="🌱",
    layout="wide"
)

# ==================================
# CUSTOM CSS
# ==================================

st.markdown("""
<style>

.stApp{
background: linear-gradient(
135deg,
#f5fff5,
#eef9f0
);
}

/* Sidebar */

section[data-testid="stSidebar"]{
background-color:#1B4332;
}

section[data-testid="stSidebar"] *{
color:white;
}

/* Button */

.stButton > button{
background-color:#2E8B57;
color:white;
border:none;
border-radius:10px;
height:3em;
width:100%;
font-size:18px;
font-weight:bold;
}

.stButton > button:hover{
background-color:#228B22;
}

/* Metric Cards */

div[data-testid="stMetric"]{
background:white;
padding:15px;
border-radius:12px;
box-shadow:0px 3px 8px rgba(0,0,0,0.1);
}

</style>
""", unsafe_allow_html=True)

# ==================================
# MODEL
# ==================================

model = joblib.load("model.pkl")

# ==================================
# TOP 3 FUNCTION
# ==================================

def get_top_3_predictions(model, sample):

    probabilities = model.predict_proba(sample)[0]

    classes = model.classes_

    result = pd.DataFrame({
        "Crop": classes,
        "Probability": probabilities
    })

    result = result.sort_values(
        by="Probability",
        ascending=False
    )

    return result.head(3)

# ==================================
# HERO SECTION
# ==================================

st.markdown("""
<div style="
background:linear-gradient(135deg,#1B4332,#2E8B57,#4CAF50);
padding:35px;
border-radius:20px;
text-align:center;
color:white;
margin-bottom:20px;
">

<h1>🌱 Smart Crop Recommendation System</h1>

<h3>AI Powered Agricultural Intelligence</h3>

<p>
Predict the most suitable crop using soil nutrients,
temperature, humidity, pH and rainfall data.
</p>

</div>
""", unsafe_allow_html=True)

# ==================================
# SIDEBAR
# ==================================

st.sidebar.title("🌱 Smart Crop AI")

st.sidebar.info(
    """
Enter soil and weather values to get
the best crop recommendation.
"""
)
st.sidebar.markdown("### 📊 Project Stats")

st.sidebar.write("✅ Accuracy: 99.3%")
st.sidebar.write("🌾 Supported Crops: 22")
st.sidebar.write("🤖 ML Models: 3")
# ==================================
# PROJECT STATS
# ==================================

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Accuracy",
        "99.3%"
    )

with col2:
    st.metric(
        "Crops Supported",
        "22"
    )

with col3:
    st.metric(
        "ML Models",
        "3"
    )

st.markdown("<br>", unsafe_allow_html=True)

# ==================================
# FEATURES
# ==================================

st.subheader("🚀 Features")

f1, f2, f3 = st.columns(3)

with f1:
    st.success("🌾 Crop Prediction")

with f2:
    st.info("🏆 Top 3 Recommendations")

with f3:
    st.warning("📊 Feature Analysis")

st.markdown("<br>", unsafe_allow_html=True)

# ==================================
# INPUT SECTION
# ==================================

st.subheader("🧪 Enter Soil and Weather Details")

col1, col2 = st.columns(2)

with col1:

    N = st.number_input(
        "Nitrogen (N)",
        value=90.0
    )

    P = st.number_input(
        "Phosphorus (P)",
        value=42.0
    )

    K = st.number_input(
        "Potassium (K)",
        value=43.0
    )

    temperature = st.number_input(
        "Temperature",
        value=20.0
    )

with col2:

    humidity = st.number_input(
        "Humidity",
        value=80.0
    )

    ph = st.number_input(
        "pH",
        value=6.5
    )

    rainfall = st.number_input(
        "Rainfall",
        value=202.0
    )

# ==================================
# PREDICTION
# ==================================

if st.button("🌾 Recommend Crop"):

    sample = pd.DataFrame({
        "N": [N],
        "P": [P],
        "K": [K],
        "temperature": [temperature],
        "humidity": [humidity],
        "ph": [ph],
        "rainfall": [rainfall]
    })

    top3 = get_top_3_predictions(
        model,
        sample
    )

    crop = top3.iloc[0]["Crop"]

    # ==========================
    # BEST CROP
    # ==========================

    st.markdown("<br>", unsafe_allow_html=True)

    st.markdown(f"""
    <div style="
    background:white;
    padding:20px;
    border-radius:15px;
    box-shadow:0px 4px 10px rgba(0,0,0,0.1);
    ">

    <h2>🌾 Recommended Crop: {crop.upper()}</h2>

    </div>
    """, unsafe_allow_html=True)

    # ==========================
    # TOP 3
    # ==========================

    st.subheader("🏆 Top 3 Crop Recommendations")

    for i, row in enumerate(
        top3.itertuples(),
        start=1
    ):

        probability = round(
            row.Probability * 100,
            2
        )

        if i == 1:
            medal = "🥇"
        elif i == 2:
            medal = "🥈"
        else:
            medal = "🥉"

        st.write(
            f"{medal} {row.Crop.upper()}"
        )

        st.progress(
            float(row.Probability)
        )

        st.write(
            f"{probability}% Confidence"
        )

    # ==========================
    # CROP DETAILS
    # ==========================


    if crop in crop_info:

        image_path = f"images/{crop}.jpeg"

        left, right = st.columns([1, 2])

        with left:

            try:
                st.image(
                    image_path,
                    width=250
                )
            except:
                st.warning(
                    "Image not found."
                )

        with right:

            st.subheader(
                f"{crop_info[crop]['emoji']} {crop.upper()}"
            )

            st.info(
                f"""
    💧 Water Need: {crop_info[crop]["water"]}

    🌦 Season: {crop_info[crop]["season"]}
    """
            )

# ==================================
# FOOTER
# ==================================

st.markdown("---")

st.markdown("""
<center>

Built with ❤️ using Python, Scikit-Learn, Streamlit, Pandas and Machine Learning

</center>
""", unsafe_allow_html=True)
# selected_crop = st.selectbox(
#     "🌾 Explore Crops",
#     sorted(crop_info.keys())
# )