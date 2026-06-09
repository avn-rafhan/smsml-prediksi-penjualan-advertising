import mlflow
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score, mean_absolute_error
import numpy as np

# Eksperimen disimpan pada Tracking UI
mlflow.set_tracking_uri("http://127.0.0.1:5000/")

# Menyimpan Data Hasil Pelatihan
mlflow.set_experiment("Prediksi Sales dengan Advertising")

data = pd.read_csv("advertising_preprocessing.csv")

X_train, X_test, y_train, y_test = train_test_split(
    data.drop("Sales", axis=1),
    data["Sales"],
    random_state=42,
    test_size=0.2
)

input_example = X_train[0:5]

with mlflow.start_run():
    mlflow.autolog()
    
    # Train model
    model = LinearRegression()
    mlflow.sklearn.log_model(
        sk_model=model,
        artifact_path="model",
        input_example=input_example
    )
    model.fit(X_train, y_train)
    
    # Log metrics
    y_pred = model.predict(X_test)
    mse = mean_squared_error(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)
    r2 = r2_score(y_test, y_pred)
    
    mlflow.log_metric("mse", mse)
    mlflow.log_metric("mae", mae)
    mlflow.log_metric("r2_score", r2)