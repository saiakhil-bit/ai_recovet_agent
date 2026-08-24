AI Revenue Recovery System

An AI-powered payment recovery system that predicts the probability of recovering failed transactions and recommends the best recovery action — Retry Now, Retry Later, or Do Not Retry.

📌 Project Overview

Failed digital payments can result in significant revenue loss. Retrying every failed payment blindly may also lead to unnecessary retry attempts and a poor customer experience.

This project uses Machine Learning to analyze failed payment characteristics and estimate the probability of successful recovery.

The system provides:

Recovery probability
AI-based recovery decision
Expected recovery amount
Revenue recovery analytics
Transaction-level history
Interactive Streamlit dashboard
🎯 Objectives
Predict whether a failed payment can be recovered.
Estimate the probability of successful payment recovery.
Recommend the best retry strategy.
Analyze recovered revenue and revenue at risk.
Provide an easy-to-use dashboard for business analysis.
🔄 System Workflow
Failed Payment
      ↓
Transaction Data
      ↓
Data Preprocessing
      ↓
Machine Learning Model
      ↓
Recovery Probability
      ↓
AI Decision
      ↓
Retry Now / Retry Later / Do Not Retry
📊 Input Features

The machine learning model uses the following features:

Feature	Description
amount	Failed transaction amount
failure_reason	Reason for payment failure
retry_count	Number of retry attempts
previous_failures	Customer's previous payment failures
customer_tenure_months	Customer relationship duration

The failure reason is converted into numerical form using a Label Encoder.

🤖 AI Decision Logic

The system converts the model's recovery probability into a business recommendation.

Recovery Probability >= 75%
        ↓
    Retry Now
50% <= Recovery Probability < 75%
        ↓
    Retry Later
Recovery Probability < 50%
        ↓
   Do Not Retry
💰 Expected Recovery

The expected recovery amount is calculated using:

Expected Recovery = Transaction Amount × Recovery Probability

For example:

Transaction Amount = ₹10,000
Recovery Probability = 80%

Expected Recovery = ₹10,000 × 0.80
                  = ₹8,000
📈 Dashboard Features
Business Overview

The dashboard displays:

Total Failed Payments
Recovery Rate
Revenue Recovered
Revenue at Risk
Average Transaction Amount
Payment Recovery Prediction

Users can enter:

Transaction amount
Failure reason
Retry count
Previous failures
Customer tenure

The system then generates:

Recovery probability
AI decision
Expected recovery
AI recommendation
Recovery Analytics

The dashboard provides visualizations for:

Recovery rate by failure reason
Recovery rate by retry count
Recovered revenue by failure reason
Recovery success distribution
Transaction History

The dashboard also displays transaction-level information such as:

Transaction ID
Customer ID
Amount
Failure reason
Retry count
Previous failures
Customer tenure
Recovery status
Recovered amount
🛠️ Technologies Used
Python
Pandas
NumPy
Scikit-learn
Joblib
Streamlit
Matplotlib / Streamlit Charts
Jupyter Notebook
📁 Project Structure
ai_recovery_agent/
│
├── recovery/
│   └── recovery_model.pkl
│
├── label_encoder.pkl
├── transactions.csv
├── app.py
├── requirements.txt
└── README.md

The exact folder structure may vary depending on where the trained model and dataset are stored.

⚙️ Installation

Clone the repository:

git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git

Move into the project directory:

cd ai_recovery_agent

Install the required packages:

pip install -r requirements.txt
▶️ Run the Application

Start the Streamlit application:

streamlit run app.py

The dashboard will open in your browser.

📦 Required Files

The application requires:

recovery_model.pkl
label_encoder.pkl
transactions.csv

These files are loaded by the Streamlit application to perform predictions and display analytics.

🧪 Example Prediction

Example input:

Transaction Amount: ₹10,000
Failure Reason: Insufficient Balance
Retry Count: 1
Previous Failures: 0
Customer Tenure: 24 months

The model generates a recovery probability.

Based on the probability, the system recommends:

Retry Now

or

Retry Later

or

Do Not Retry

The actual prediction depends on the trained machine learning model.

📌 Business Impact

The system is designed to help payment platforms:

Identify high-probability recovery opportunities.
Reduce unnecessary payment retries.
Prioritize failed transactions intelligently.
Estimate potential revenue recovery.
Improve customer payment experience.
Make data-driven recovery decisions.
🚀 Future Enhancements

Possible improvements include:

Real-time payment data integration
More advanced ML models
Customer segmentation
Dynamic retry timing
Cost-aware retry optimization
Automated payment retry scheduling
Real-time monitoring
Model performance monitoring
Integration with payment gateway APIs
Explainable AI for recovery decisions
⚠️ Disclaimer

This project is a machine learning prototype built using synthetic transaction data for educational and demonstration purposes. It is not connected to real Razorpay payment systems or real customer payment information.

👨‍💻 Author

Sai Akhil

B.Tech Computer Science Engineering

⭐ Project

AI-Powered Revenue Recovery System
