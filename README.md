# 🌐 Phishing URL Detector

## 📌 Overview

This project is a Python-based tool that detects phishing URLs using heuristic analysis. It evaluates URLs based on security indicators such as HTTPS usage, suspicious keywords, and abnormal patterns to classify them as safe, suspicious, or phishing.

---

## 🚀 Features

* 🔍 Single URL analysis
* 📂 Bulk URL scanning from file
* ⚠️ Detection of suspicious patterns
* 📊 CSV report generation
* 🧩 Modular and clean code structure

---

## 🛠️ Technologies Used

* Python
* Regular Expressions (Regex)
* File Handling
* CSV Module

---

## 📁 Project Structure

```bash
phishing-detector/
│
├── main.py
├── analyzer.py
├── utils.py
├── config.py
├── sample_urls.txt
├── report.csv
├── requirements.txt
└── README.md
```

---

## ▶️ How to Run

```bash
python main.py
```

Choose:

```text
1 → Analyze single URL  
2 → Analyze URLs from file  
```

---

## 📄 Sample Input (sample_urls.txt)

```
https://google.com
http://login-bank.xyz
http://192.168.1.1/login
```

---

## 📊 Output

* Console results (Safe / Suspicious / Phishing)
* CSV file: `report.csv`

---

## 🧠 Detection Logic

* HTTPS check
* URL length
* Suspicious keywords
* Subdomain count
* IP-based URLs

---


