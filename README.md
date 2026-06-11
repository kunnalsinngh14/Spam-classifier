# 📩 SMS Spam Detector

A simple Machine Learning web application that classifies SMS messages as **Spam** or **Not Spam** using **Logistic Regression**, **TF-IDF Vectorization**, and **Streamlit**.

---

## 🚀 Features

* Detects whether an SMS message is spam or legitimate.
* Uses TF-IDF text vectorization.
* Logistic Regression model with hyperparameter tuning using GridSearchCV.
* Simple Streamlit-based user interface.
* Trained on the SMS Spam Collection Dataset.

---

## 🛠️ Tech Stack

* Python
* NumPy
* Pandas
* Matplotlib
* Scikit-Learn
* Streamlit

---

## 📂 Project Structure

```text
SMS-Spam-Detector/
│
├── app.py                # Streamlit web application
├── src.ipynb             # Model training notebook
├── spam.csv              # Dataset
├── model.pkl             # Trained model
├── vectorizer.pkl        # Saved TF-IDF vectorizer
├── requirements.txt      # Project dependencies
└── README.md
```

---

## 📊 Model Training Pipeline

1. Load SMS dataset.
2. Remove unnecessary columns.
3. Convert labels:

   * Ham → 1
   * Spam → 0
4. Split dataset into training and testing sets.
5. Convert text into numerical features using TF-IDF.
6. Train a Logistic Regression model.
7. Use GridSearchCV to find the best hyperparameters.
8. Save the trained model and vectorizer using Pickle.

---

## 🔍 Best Hyperparameters

```python
{
    'C': 40,
    'max_iter': 15,
    'penalty': 'l2'
}
```

**Best Cross Validation Score:** `97.67%`

---

## 📈 Model Performance

### Accuracy

```text
97.49%
```

### Confusion Matrix

```text
[[ 194   17]
 [  25 1436]]
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/SMS-Spam-Detector.git
cd SMS-Spam-Detector
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Application

```bash
streamlit run app.py
```

---

## 💻 Usage

1. Open the Streamlit application in your browser.
2. Enter an SMS message.
3. Click the **Predict** button.
4. The model will classify the message as:

   * **Spam**
   * **Not Spam**

---

## 📷 Example

**Input:**

```text
Congratulations! You have won a free iPhone. Click here to claim.
```

**Output:**

```text
Spam
```


---

© 2026 Kunal Singh

