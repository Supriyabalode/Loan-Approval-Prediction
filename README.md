# 🏦 Loan Approval Prediction using Machine Learning

## 📌 Project Overview
The Loan Approval Prediction project uses Machine Learning algorithms to predict whether a loan application is likely to be approved or rejected based on applicant information.

The project includes data preprocessing, exploratory data analysis, model training, evaluation, and a web application built using Streamlit.

## 🎯 Objectives
- Analyze loan applicant data.
- Handle missing values and categorical variables.
- Perform data preprocessing and feature scaling.
- Train and compare multiple Machine Learning models.
- Predict loan approval for new applicants.
- Build an interactive web application using Streamlit.

## 📂 Dataset
The project uses the Loan Prediction dataset containing applicant details such as:
- Gender
- Marital Status
- Dependents
- Education
- Self Employment
- Applicant Income
- Co-applicant Income
- Loan Amount
- Loan Amount Term
- Credit History
- Property Area
- Loan Status (Target Variable)

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit
- Joblib
- Jupyter Notebook

## 🤖 Machine Learning Algorithms
Three classification algorithms were trained and evaluated:

| Algorithm | Accuracy |
|---|---:|
| Logistic Regression | 86.18% |
| Random Forest | 85.37% |
| Decision Tree | 84.55% |

**Best-performing model:** Logistic Regression based on test accuracy.

## 📊 Key Findings
- Credit History was the most influential feature in the Random Forest model.
- Applicant Income and Loan Amount also contributed to predictions.
- Logistic Regression achieved the highest test accuracy among the three models.

## 🌐 Streamlit Web Application
An interactive web application allows users to enter applicant details and receive a predicted loan status along with estimated class probabilities.

### Run the application locally

1. Clone the repository:
   ```bash
   git clone YOUR_GITHUB_REPOSITORY_URL
   ```

2. Navigate to the project folder:
   ```bash
   cd Loan_Approval_Prediction
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the Streamlit application:
   ```bash
   streamlit run app.py
   ```

## 📁 Project Structure
Loan_Approval_Prediction/
│
├── app.py
├── loan_model.pkl
├── loan_scaler.pkl
├── model_columns.pkl
├── requirements.txt
├── Loan_Approval_Prediction.ipynb
└── README.md
```

*Adjust the notebook filename and file structure above to match your actual repository.*

## 🚀 Future Improvements
- Improve model performance through hyperparameter tuning.
- Use a complete Scikit-learn preprocessing pipeline.
- Add more visualizations and model evaluation metrics.
- Deploy the Streamlit application online.


## ▶️ How to Run the Project

Follow these steps to run the Loan Approval Prediction project on your local system.

### Step 1: Clone the Repository
```bash
git clone https://github.com/Supriyabalode/Loan_Approval_Prediction.git

### Step 2: Navigate to the Project Folder
```bash
cd Loan_Approval_Prediction
```

### Step 3: Install Required Libraries
```bash
pip install -r requirements.txt
```

### Step 4: Run the Streamlit Application
```bash
streamlit run app.py
```

### Step 5: Open the Application
Streamlit will open the application in your browser.

If it does not open automatically, visit:
```text
http://localhost:8501
```

### Step 6: Make a Prediction
- Enter the applicant details.
- Click the **Predict Loan Status** button.
- View the predicted loan status and probabilities.




## 👩‍💻 Author
**Supriya Balode**
