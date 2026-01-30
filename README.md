# WhatsApp Chat Analyzer

## 📌 Project Overview

The **WhatsApp Chat Analyzer** is a Python-based data analysis project that helps users understand and visualize patterns in WhatsApp chat data. By uploading an exported WhatsApp chat file, the application processes the data and provides meaningful insights such as message statistics, activity timelines, emoji usage, and user-wise analysis.

This project is useful for understanding communication behavior in personal or group chats and demonstrates practical use of data preprocessing, analysis, and visualization.

---

## 🎯 Objectives

* Analyze WhatsApp chat data in a simple and user-friendly way
* Extract meaningful insights from raw text data
* Visualize chat patterns using graphs and charts
* Apply Python libraries for real-life data analysis

---

## 🛠️ Technologies Used

* **Python**
* **Streamlit** – for building the web interface
* **Pandas** – for data manipulation and analysis
* **Matplotlib / Seaborn** – for data visualization
* **Emoji** – for emoji analysis
* **Regular Expressions (re)** – for text preprocessing

---

## ⚙️ Features Implemented

* Upload WhatsApp chat (.txt file)
* Display raw chat data in tabular form
* Overall statistics:

  * Total messages
  * Total words
  * Media messages count
  * Links shared
* User-wise analysis (for group chats)
* Most active users
* Monthly and daily activity timeline
* Activity heatmap
* Emoji usage analysis
* Word frequency analysis
  n---

## 🔄 Working Flow

1. User exports a WhatsApp chat (without media)
2. Chat file is uploaded through the Streamlit interface
3. Text data is preprocessed and cleaned
4. Data is converted into a structured DataFrame
5. Various analyses and visualizations are generated

---

## ▶️ How to Run the Project

1. Clone the repository

   ```bash
   git clone <repository-link>
   cd WhatsappChat_Analyzer
   ```
2. Install required libraries

   ```bash
   pip install -r requirements.txt
   ```
3. Run the Streamlit app

   ```bash
   streamlit run app.py
   ```
4. Upload a WhatsApp chat `.txt` file and explore the analysis

---

## 📈 Use Cases

* Understanding personal or group chat behavior
* Identifying most active users in a group
* Analyzing messaging trends over time
* Academic mini-project / final-year project

---

## 🚧 Limitations

* Supports only exported WhatsApp text files
* Language-dependent (works best with English chats)
* Media content itself is not analyzed, only counted

---

## 🔮 Future Enhancements

* Support for multiple languages
* Sentiment analysis of messages
* Advanced NLP-based insights
* Chat comparison feature
* Export analysis reports as PDF

---

## 👩‍💻 Author

**Gauri**
Computer Science Engineering Student

---

## 📄 Conclusion

The WhatsApp Chat Analyzer is a practical data analysis project that converts raw chat data into valuable insights. It demonstrates real-life application of Python, data preprocessing, and visualization techniques.
