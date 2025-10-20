# 🩺 Insurance Cost Predictor (ML Model)

## 📖 Overview
This project predicts **medical insurance costs** based on various user attributes such as age, BMI, number of children, smoking habits, and region.  
Using a **Linear Regression** model, it achieves around **75% prediction accuracy** on the dataset.

The project provides valuable insights into how different features influence insurance pricing and helps in estimating costs for new individuals.

---

## 🧠 Features
- Predicts **insurance charges** for individuals.
- Built using **Linear Regression** from scikit-learn.
- Visualizes key patterns using **Seaborn** and **Matplotlib**.
- Saves and loads the trained model using **Pickle**.
- Integrated into a **Streamlit app** for interactive use.

---

## 🧰 Tech Stack

| Category | Tools/Libraries Used |
|-----------|----------------------|
| **Programming Language** | Python |
| **Data Handling** | NumPy, Pandas |
| **Visualization** | Matplotlib, Seaborn |
| **Machine Learning** | scikit-learn (Linear Regression) |
| **Model Saving** | Pickle |
| **Deployment** | Streamlit |

---

## ⚙️ Workflow
1. **Data Preprocessing**  
   - Handling missing data  
   - Encoding categorical variables  
   - Feature scaling  

2. **Exploratory Data Analysis (EDA)**  
   - Correlation heatmaps  
   - Distribution plots for each feature  

3. **Model Training**  
   - Linear Regression implementation via scikit-learn  
   - Model performance evaluated using R² score (~0.75)  

4. **Model Saving & Deployment**  
   - Trained model serialized using Pickle  
   - Streamlit app created for user input and prediction  

---

## 🚀 How to Run Locally
```bash
# Clone the repository
git clone https://github.com/Paras090909/insurance-cost-predictor.git

# Navigate into the project folder
cd insurance-cost-predictor

# Install dependencies
pip install -r requirements.txt

# Run Streamlit app
streamlit run app.py
