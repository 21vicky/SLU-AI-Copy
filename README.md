# 🧠 SLU-AI — Spoken Language Understanding

**Day 22 / 30 Days AI Challenge**

SLU-AI is a lightweight Natural Language Understanding system that analyzes user commands, identifies their intent, and extracts important information (entities) using Machine Learning and Regex-based techniques.

## 🚀 Project Overview

- **Intent Classification:** TF-IDF + Logistic Regression
- **Entity Extraction:** Regex-based extraction
- **Supported Intents:** 8
- **Interface:** Streamlit
- **Language:** Python

## 📸 Application Screenshot

![SLU-AI Dashboard](assets/slu-dashboard.png)

## ✨ Features

- Predicts the intent behind natural language commands.
- Extracts time, date, location, reminders, applications, and search queries.
- Displays the top 3 intent predictions.
- Shows model confidence scores.
- Provides an interactive command analysis dashboard.
- Maintains recent command history during the session.

## 🧩 Supported Intents

| Intent | Example |
|---|---|
| Set Alarm | Wake me up at 7 AM |
| Create Reminder | Remind me to call my friend |
| Get Weather | What's the weather in Chennai? |
| Play Music | Play relaxing Tamil songs |
| Open Application | Open Chrome |
| Search Web | Find Python tutorials |
| Get Time | Tell me the current time |
| Greeting | Hello, good morning |

## 🏗️ Project Architecture

```text
             USER COMMAND
                   |
                   v
          STREAMLIT INTERFACE
                   |
                   v
          predict_intent()
                   |
          +--------+--------+
          |                 |
          v                 v
     TF-IDF VECTOR     ENTITY EXTRACTION
          |              (REGEX)
          v                 |
    LOGISTIC REGRESSION     |
          |                 |
          v                 v
      INTENT PREDICTION + ENTITIES
                   |
                   v
             SLU OUTPUT
                   |
                   v
          STREAMLIT DASHBOARD
```

## 🔄 Workflow

1. User enters a natural language command.
2. TF-IDF converts the text into numerical features.
3. Logistic Regression predicts the most likely intent.
4. Regex extracts relevant entities from the command.
5. The application combines the intent, confidence, and entities.
6. Streamlit displays the analysis and top predictions.

## 📊 Model Performance

- **Dataset:** 217 command samples
- **Intent Classes:** 8
- **Train/Test Split:** 80/20
- **Test Accuracy:** 93.18%
- **Macro F1-score:** 0.93

*Note: These are preliminary results from a small dataset and test split. They do not guarantee performance on unseen real-world commands.*

## 🛠️ Tech Stack

- Python
- Pandas
- Scikit-learn
- TF-IDF
- Logistic Regression
- Regular Expressions
- Streamlit
- Plotly
- Joblib

## 📁 Project Structure

```text
SLU-AI/
│
├── app.py
├── train.py
├── predict.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── dataset/
│   ├── intents.csv
│   └── expand_dataset.py
│
├── models/
│   └── slu_intent_model.pkl
│
└── utils/
    └── entity_extractor.py
```

## ⚙️ Installation & Execution

### 1. Clone the repository

```bash
git clone https://github.com/21vicky/SLU-AI.git
cd SLU-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
streamlit run app.py
```

## ⚠️ Current Limitations

- The system currently accepts text commands, not live voice input.
- Entity extraction uses predefined regex patterns.
- It analyzes commands but does not actually execute alarms, reminders, or applications.
- Performance depends on the training dataset.

## 🔮 Future Enhancements

- Speech-to-text integration.
- More diverse training data.
- Improved entity extraction using NLP.
- Real command execution through action handlers.
- Text-to-speech responses.

## 👨‍💻 Author

**Vignesh U.**

GitHub: [@21vicky](https://github.com/21vicky)

---

**30 Days AI Challenge | Day 22 — SLU-AI**