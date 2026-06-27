# 🩺 Healthcare Insurance Premium Prediction System

An end-to-end Machine Learning application that predicts an individual's annual health insurance premium based on demographic, lifestyle, financial, and medical risk factors.

**Python • Scikit-learn • XGBoost • Streamlit • Pandas • NumPy • Joblib**

**Machine Learning | Feature Engineering | Model Deployment | Streamlit**

The Healthcare Insurance Premium Prediction System leverages advanced feature engineering and regression models to estimate an individual's annual insurance premium. The application analyzes personal, financial, lifestyle, and medical attributes to provide accurate premium estimates that can assist insurance providers and customers in making informed decisions.

---

# 📖 Description

## 🔹 What it does

Predicts the estimated annual health insurance premium by analyzing multiple customer attributes such as age, income, insurance plan, genetic risk, smoking habits, BMI category, employment status, medical history, and number of dependants.

## 🔹 What problem it solves

Insurance premium estimation is often a manual, time-consuming process that requires evaluating multiple risk factors. This application automates premium estimation using machine learning, providing consistent, scalable, and data-driven predictions.

## 🔹 Motivation

This project was developed to demonstrate an end-to-end Machine Learning workflow, including data preprocessing, feature engineering, model training, hyperparameter tuning, evaluation, and deployment using Streamlit, while addressing a real-world healthcare insurance pricing problem.

---


### 🎥 Live Demo

🚀 **Try the application here:**

**[Healthcare Premium Prediction System - Live Demo](https://huggingface.co/spaces/swapnapapireddy3/Healthcare-Premium-Prediction-using-Regression)**


---

# 📂 Folder Structure

```
Healthcare_Insurance_Premium_Prediction/
│
├── README.md                          # Project documentation
├── app.py                             # Streamlit application
├── prediction_helper.py               # Prediction pipeline and preprocessing logic
│
├── eda_part_1.py                      # Data cleaning, EDA, feature engineering, and model development
├── file_for_young.py                  # Training pipeline for young-age customer model
├── file_for_young_with_gr.py          # Training pipeline with genetic risk feature (young customers)
├── file_for_rest.py                   # Training pipeline for remaining age groups
├── file_for_rest_with_gr.py           # Training pipeline with genetic risk feature (remaining customers)
├── new_one.py                         # Additional experimentation and model analysis
│
├── model_young.joblib                 # Trained regression model for young customers
├── model_rest.joblib                  # Trained regression model for remaining customers
├── scaler_young.joblib                # MinMaxScaler for young customer model
├── scaler_rest.joblib                 # MinMaxScaler for remaining customer model
│
├── premiums.xlsx                      # Original insurance premium dataset
├── premiums_young.xlsx                # Dataset filtered for young customers
├── premiums_rest.xlsx                 # Dataset filtered for remaining customers
├── premiums_young_with_gr.xlsx        # Young customer dataset with genetic risk feature
│
└── requirements.txt                   # Python project dependencies
```



---

# ⚙️ Installation Steps

## 1. Clone the repository

```bash
git clone <repository_url>

cd Healthcare_Insurance_Premium_Prediction
```

## 2. Create a virtual environment

```bash
python -m venv .venv
```

### Windows

```bash
.venv\Scripts\activate
```

### macOS/Linux

```bash
source .venv/bin/activate
```

---

## 3. Install dependencies

```bash
pip install --upgrade pip

pip install -r requirements.txt
```

---

## 4. Verify project files

Ensure the following files exist:

```
model_young.joblib

model_rest.joblib

scaler.joblib

prediction_helper.py

app.py
```

---

# ▶️ Execution Steps

Launch the Streamlit application:

```bash
streamlit run app.py
```

The application will open in your default browser.

---

# 🩺 User Workflow

1. Enter personal information.
2. Provide financial details.
3. Select insurance plan.
4. Enter lifestyle information.
5. Specify medical history.
6. Submit the form.
7. View the predicted annual insurance premium.

---

# 📊 Input Features

The prediction model considers:

* Age
* Gender
* Annual Income (Lakhs)
* Income Level
* Region
* Marital Status
* Number of Dependants
* BMI Category
* Smoking Status
* Employment Status
* Insurance Plan
* Genetic Risk Score
* Medical History

---

# ⚙️ Machine Learning Pipeline

### Data Cleaning

* Missing value removal
* Invalid age filtering
* Income outlier removal using percentile threshold
* Data consistency checks

### Feature Engineering

* Medical history decomposition
* Disease risk scoring
* Normalized health risk score generation
* One-hot encoding of categorical variables
* Min-Max feature scaling
* Multicollinearity reduction using Variance Inflation Factor (VIF)

### Model Development

Models evaluated:

* Linear Regression
* Ridge Regression
* XGBoost Regressor

Hyperparameter tuning:

* RandomizedSearchCV

Evaluation Metrics:

* R² Score
* RMSE
* MAE
* Residual Analysis

---

# 🚀 Application Features

* Predicts annual health insurance premium instantly.
* Uses separate optimized models for different age groups.
* Automated preprocessing identical to training pipeline.
* Feature engineering for medical risk assessment.
* Streamlit-based interactive interface.
* Fast inference using Joblib serialized models.
* Scalable architecture for future model upgrades.

---

# 🛠️ Technologies Used

* Python 3.10+
* Pandas
* NumPy
* Scikit-learn
* XGBoost
* Joblib
* Matplotlib
* Seaborn
* Streamlit
* OpenPyXL

---

# 📈 Model Performance

The project evaluates multiple regression algorithms and selects the best-performing model based on:

* Highest R² Score
* Lowest RMSE
* Lowest MAE
* Generalization performance on unseen data

---

# 🚀 Future Enhancements

* Docker containerization
* Cloud deployment (AWS, Azure, GCP)
* Premium explanation using SHAP values
* Insurance recommendation engine
* User authentication
* Premium comparison dashboard
* PDF report generation
* API deployment using FastAPI
* Continuous model retraining pipeline

---

# 🙏 Acknowledgements

Special thanks to the open-source communities behind:

* Scikit-learn
* XGBoost
* Streamlit
* Pandas
* NumPy
* Matplotlib
* Seaborn

whose tools made this project possible.

---

# ⚠️ Disclaimer

This application is intended solely for educational and demonstration purposes.

Predicted insurance premiums are generated using machine learning models trained on historical data and should not be interpreted as official quotations provided by insurance companies.

---

# 📌 Quick Tips

* Ensure all mandatory fields are completed before prediction.
* Use realistic customer information for accurate estimates.
* The preprocessing pipeline used during prediction matches the training pipeline.
* Separate models are automatically selected based on the customer's age group.
* Retrain the models whenever new data becomes available to maintain prediction accuracy.

This README is structured professionally for GitHub, clearly explains your end-to-end ML pipeline, and is suitable for showcasing the project in your portfolio or resume.
