# 🏏 IPL Match Win Probability Predictor

<p align="center">
  <strong>Predict the winning probability of IPL teams using Machine Learning.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python" />
  <img src="https://img.shields.io/badge/Streamlit-Web%20App-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/Machine%20Learning-scikit--learn-orange?logo=scikitlearn" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 📌 Overview

**IPL Match Win Probability Predictor** is a Machine Learning-powered web application that predicts the winning probabilities of two competing teams during an ongoing IPL match.

The application analyzes the current match situation, including batting and bowling teams, host city, target score, current score, overs completed, and wickets lost, to estimate each team's probability of winning.

Built using **Python, Streamlit, Pandas, and Scikit-learn**, this project demonstrates how Machine Learning can be integrated into an interactive web application to solve a real-world sports analytics problem.

## ✨ Features

- 🏏 **Team Selection:** Select batting and bowling teams from the available IPL teams.
- 📍 **Venue Selection:** Choose the host city of the match.
- 🎯 **Live Match Situation:** Enter the target score, current score, overs completed, and wickets lost.
- 🤖 **ML-Based Prediction:** Uses a pre-trained Machine Learning pipeline to calculate winning probabilities.
- 📊 **Match Statistics:** Displays calculated match information, including runs remaining, balls remaining, wickets remaining, current run rate, and required run rate.
- 📈 **Win Probability:** Estimates the winning probability of both competing teams.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and feature preparation |
| NumPy | Numerical computations |
| Scikit-learn | Machine Learning pipeline and predictions |
| Joblib | Loading the saved ML model |

## ⚙️ How It Works

The application follows a simple Machine Learning prediction workflow.

### 1. Input Match Information

The user provides the following information:

- Batting Team
- Bowling Team
- Host City
- Target Score
- Current Score
- Overs Completed
- Wickets Lost

### 2. Feature Engineering

The application calculates important match statistics from the provided inputs.

**Runs Remaining**

```python
runs_left = target - score
```

**Balls Remaining**

```python
ball_left = 120 - (overs * 6)
```

**Wickets Remaining**

```python
wickets_remaining = 10 - wickets
```

**Current Run Rate (CRR)**

```python
crr = score / overs
```

**Required Run Rate (RRR)**

```python
rrr = (runs_left * 6) / ball_left
```

### 3. Machine Learning Prediction

The calculated features are organized into a Pandas DataFrame and passed to the pre-trained Machine Learning pipeline.

```python
result = pipe.predict_proba(input_df)
```

The model returns the probabilities associated with the two possible outcomes.

### 4. Display Results

The application displays the estimated winning probabilities of both teams.

Example output:

```text
Chennai Super Kings: 65.42% chance of winning
Mumbai Indians: 34.58% chance of winning
```

*The values above are illustrative and not an actual prediction.*

## 🚀 Getting Started

Follow these steps to run the project locally.

### Prerequisites

Make sure you have installed:

- Python
- pip
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/saurabh2413001/ipl-streamlit-app.git
```

### 2. Navigate to the Project Directory

```bash
cd ipl-streamlit-app
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the Application

```bash
streamlit run app.py
```

The application will start locally, usually at:

```text
http://localhost:8501
```

## 📂 Project Structure

```text
ipl-streamlit-app/
│
├── app.py                # Main Streamlit application
├── pipe.joblib           # Pre-trained ML pipeline
├── requirements.txt      # Python dependencies
├── requirement.txt       # Additional dependency file
├── setup.sh              # Streamlit deployment configuration
├── procfile              # Application startup command
├── .gitignore            # Git ignored files
└── README.md             # Project documentation
```

## 💡 Learning Outcomes

Through this project, I explored:

- Building interactive web applications using Streamlit.
- Integrating Machine Learning models into Python applications.
- Preparing structured input features using Pandas.
- Using `predict_proba()` for probability-based predictions.
- Understanding cricket match statistics and their role in predictive analytics.
- Managing Python dependencies and deploying web applications.

## 🔮 Future Improvements

- Add probability visualization using interactive charts.
- Improve input validation and error handling.
- Include additional match statistics and historical performance.
- Add model evaluation metrics such as accuracy, precision, recall, and ROC-AUC.
- Improve the UI with a real-time match dashboard.
- Expand prediction analysis with more detailed team and player statistics.

## ⚠️ Limitations

- Predictions depend on the performance and training data of the underlying model.
- The current implementation focuses on second-innings win probability.
- Predictions are estimates, not guarantees of actual match outcomes.
- The current implementation requires valid match-state inputs; input validation can be improved.

## 👨‍💻 Author

**Saurabh Kumar**

- GitHub: [@saurabh2413001](https://github.com/saurabh2413001)
- Project Repository: [IPL Match Win Probability Predictor](https://github.com/saurabh2413001/ipl-streamlit-app)

---

<p align="center">
  ⭐ If you found this project interesting, consider giving it a star!
</p>

<p align="center">
  Made with ❤️ and Python
</p>
