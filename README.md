# 🤖 AI Sentiment Analyzer

A fast, interactive web application that analyzes the emotional tone of text using state-of-the-art Artificial Intelligence. 

Built in Python using **Streamlit** for the web interface and a pre-trained **DistilBERT** model from Hugging Face for natural language processing.

---

## ✨ Features
* **Real-Time Analysis**: Processes sentences instantly using a local AI pipeline.
* **Smart UI**: Changes color dynamically—green for joyful/positive text, red for critical/negative text.
* **Confidence Scoring**: Shows exactly how sure the AI is about its emotional prediction.

---

## 🛠️ Installation & Setup

Follow these quick steps to run this project on your own computer:

### 1. Download the Project Files
Clone this repository or download the code files into a local folder on your PC.

### 2. Install Required Tools
Open your terminal or command prompt inside your project folder and install the necessary software libraries:
```bash
pip install transformers torch streamlit
```

### 3. Launch the Application
Run the following bypass command to start your local web server:
```bash
python -m streamlit run web_app.py
```

### 4. Open in Your Browser
The terminal will display a local address. Open your internet browser and navigate to:
```text
http://localhost:8501
```

*Note: The very first text entry you analyze will take roughly 30 seconds while the computer automatically downloads the lightweight core language model components. Future text checks will trigger instantly.*

---

## 💻 Tech Stack Used
* **Language:** Python
* **Web Layout:** Streamlit
* **AI Engine:** Hugging Face Transformers (`distilbert-base-uncased-finetuned-sst-2-english`)

---


---

## 🚀 Future Roadmap & Upgrades

As I gain more competence with Python and machine learning, I plan to upgrade this project with advanced text processing capabilities:

* **Nuance & Sarcasm Tracking**: Move beyond basic words to detect mixed feelings, ironies, or subtle contexts within casual conversations.
* **Granular Emotion Detection**: Upgrade from binary *Positive/Negative* classifications to multi-label emotion categorization. The system will eventually isolate distinct emotional states such as:
  * 🤬 Anger & Frustration
  *  Joy & Excitement
  * 😞 Sadness & Disappointment
  * 😮 Surprise & Wonder
  * 😰 Fear & Anxiety
* **Alternative Model Architectures**: Experiment with fine-tuning custom models using niche datasets rather than relying solely on out-of-the-box pre-trained weights.
