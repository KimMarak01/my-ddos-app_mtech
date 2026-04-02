# 🚀 DDoS Detection System (M.Tech Project)

## 📌 Overview

This project implements a **real-time DDoS detection system** using network traffic analysis and machine learning techniques. The system captures live network packets, extracts meaningful features, and detects abnormal traffic patterns using both statistical and intelligent methods.

---

## 🎯 Objectives

* Capture real-time network traffic
* Parse and process packet-level data
* Extract features such as packet rate and flow statistics
* Detect anomalies using **dynamic thresholding**
* Build a **hybrid detection system** combining rule-based and machine learning approaches

---

## 🏗️ System Architecture

```
Incoming Traffic → Capture → Parsing → Feature Extraction 
→ Monitoring Module → Decision Engine → Mitigation → Dashboard
```

---

## ⚙️ Features

* 📡 Real-time packet capture using Tshark
* 📊 Feature extraction (packets/sec, connections, flows)
* ⚡ Dynamic threshold-based anomaly detection
* 🤖 Machine learning integration (Random Forest - planned/implemented)
* 🧩 Modular and scalable architecture

---

## 🛠️ Technologies Used

* Python
* Tshark (Wireshark)
* Pandas
* Scikit-learn (for ML)

---

## 📂 Project Structure

```
project/
│── capture.py              # Captures live network traffic
│── feature_extraction.py   # Extracts features from traffic
│── monitoring.py           # Detects anomalies using thresholds
│── main.py                 # Main pipeline
│── traffic.csv             # Captured raw data
│── rate_features.csv       # Processed features
│── alerts.csv              # Detected anomalies
```

---

## ▶️ How to Run

### 1. Capture Traffic

```bash
python capture.py
```

### 2. Run Detection Pipeline

```bash
python main.py
```

---

## 📊 Output

* `rate_features.csv` → Packet rate per IP
* `alerts.csv` → Suspicious traffic with severity levels

---

## 🧠 Detection Approach

### 🔹 Rule-Based Detection

* Uses **dynamic thresholding**
* Threshold = Mean + (k × Standard Deviation)
* Detects abnormal traffic spikes

### 🔹 Machine Learning (Planned/Integrated)

* Random Forest Classifier
* Detects complex attack patterns

---

## 🔥 Key Highlights

* Adaptive thresholding reduces false positives
* Hybrid approach improves detection accuracy
* Real-time capable architecture

---

## ⚠️ Limitations

* May miss low-rate stealth attacks
* Requires sufficient data for stable threshold calculation
* Performance depends on data quality

---

## 🚀 Future Enhancements

* Full integration of machine learning model
* Real-time streaming pipeline
* Automated mitigation (IP blocking, rate limiting)
* Dashboard visualization

---

## 👨‍💻 Author

M.Tech Project – DDoS Detection System

---

## 📌 Note

This project is developed for academic and research purposes to demonstrate real-time intrusion detection techniques.
