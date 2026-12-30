import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score, classification_report
from crop_info import crop_info

# -----------------------------
# Load Dataset
# -----------------------------
def load_data():
    df = pd.read_csv("Crop_recommendation.csv")

    print("Dataset Shape:", df.shape)

    print("\nColumns:")
    print(list(df.columns))

    print("\nMissing Values:")
    print(df.isnull().sum())

    return df


# -----------------------------
# Prepare Data
# -----------------------------
def prepare_data(df):

    X = df.drop("label", axis=1)
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    print("\nTraining Samples:", len(X_train))
    print("Testing Samples:", len(X_test))

    return X, y, X_train, X_test, y_train, y_test


# -----------------------------
# Train Models
# -----------------------------
def train_models(X_train, y_train):

    rf_model = RandomForestClassifier(
        n_estimators=100,
        random_state=42
    )

    dt_model = DecisionTreeClassifier(
        random_state=42
    )

    knn_model = KNeighborsClassifier(
        n_neighbors=5
    )

    rf_model.fit(X_train, y_train)
    dt_model.fit(X_train, y_train)
    knn_model.fit(X_train, y_train)

    print("\nModels Trained Successfully!")

    return rf_model, dt_model, knn_model


# -----------------------------
# Evaluate Models
# -----------------------------
def evaluate_models(
    rf_model,
    dt_model,
    knn_model,
    X_test,
    y_test
):

    rf_pred = rf_model.predict(X_test)
    dt_pred = dt_model.predict(X_test)
    knn_pred = knn_model.predict(X_test)

    rf_acc = accuracy_score(y_test, rf_pred)
    dt_acc = accuracy_score(y_test, dt_pred)
    knn_acc = accuracy_score(y_test, knn_pred)

    print("\nRandom Forest Accuracy:", rf_acc)
    print("Decision Tree Accuracy:", dt_acc)
    print("KNN Accuracy:", knn_acc)

    print("\nClassification Report (Random Forest):")
    print(classification_report(y_test, rf_pred))

    return rf_acc, dt_acc, knn_acc


# -----------------------------
# Save Model
# -----------------------------
def save_model(model):

    joblib.dump(model, "model.pkl")

    print("\nModel saved successfully!")
    print("File created: model.pkl")


# -----------------------------
# Feature Importance Graph
# -----------------------------
def plot_feature_importance(model, X):

    importance = model.feature_importances_

    feature_importance = pd.DataFrame({
        "Feature": X.columns,
        "Importance": importance
    })

    feature_importance = feature_importance.sort_values(
        by="Importance",
        ascending=False
    )

    print("\nFeature Importance:")
    print(feature_importance)

    plt.figure(figsize=(8, 5))

    plt.bar(
        feature_importance["Feature"],
        feature_importance["Importance"]
    )

    plt.title("Feature Importance")
    plt.xlabel("Features")
    plt.ylabel("Importance")

    plt.show()


# -----------------------------
# Model Comparison Graph
# -----------------------------
def plot_model_comparison(
    rf_acc,
    dt_acc,
    knn_acc
):

    models = [
        "Random Forest",
        "Decision Tree",
        "KNN"
    ]

    accuracies = [
        rf_acc * 100,
        dt_acc * 100,
        knn_acc * 100
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(models, accuracies)

    plt.title("Model Comparison")
    plt.ylabel("Accuracy (%)")

    plt.show()


    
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
def show_crop_details(crop_name):

    if crop_name in crop_info:

        print("\nCrop Details")

        print(
            crop_info[crop_name]["emoji"],
            crop_name.upper()
        )

        print(
            "Water Need:",
            crop_info[crop_name]["water"]
        )

        print(
            "Season:",
            crop_info[crop_name]["season"]
        )
def display_recommendations(top3):

    print("\n🏆 BEST CROPS FOR YOUR FARM\n")

    for i, row in enumerate(top3.itertuples(), start=1):

        crop = row.Crop
        probability = round(row.Probability * 100, 2)

        print(
            f"{i}. {crop.upper()} - {probability}%"
        )
# -----------------------------
# Main Function
# -----------------------------
def main():

    # Load Data
    df = load_data()

    # Prepare Data
    X, y, X_train, X_test, y_train, y_test = prepare_data(df)

    # Train Models
    rf_model, dt_model, knn_model = train_models(
        X_train,
        y_train
    )

    # Evaluate Models
    rf_acc, dt_acc, knn_acc = evaluate_models(
        rf_model,
        dt_model,
        knn_model,
        X_test,
        y_test
    )

    # Save Best Model
    save_model(rf_model)

    sample = X_test.iloc[[0]]

    top3 = get_top_3_predictions(
        rf_model,
        sample
    )

    display_recommendations(top3)
    best_crop = top3.iloc[0]["Crop"]

    show_crop_details(best_crop)

    # Visualizations
    plot_feature_importance(
        rf_model,
        X
    )

    plot_model_comparison(
        rf_acc,
        dt_acc,
        knn_acc
    )


# -----------------------------
# Run Program
# -----------------------------
if __name__ == "__main__":
    main()