# 🇹🇼 Taiwan Cafe Nomad Agent (adk-tw-cafe)

這是一個專為台灣數位游牧民族設計的 AI 代理人，使用 Google ADK 建構。
它可以協助你尋找適合工作的咖啡廳，提供 WiFi 穩定度、插座狀況等資訊。
資料來源：[Cafe Nomad](https://cafenomad.tw/)。

This is an AI agent designed for digital nomads in Taiwan, built with Google ADK.
It helps you find work-friendly cafes, providing info on WiFi stability, socket availability, etc.
Data Source: [Cafe Nomad](https://cafenomad.tw/).

## ✨ Features
- 🔍 **Search Cafes**: Find cafes by city, district, or keyword.
- 📶 **WiFi & Socket Info**: Filter by WiFi rating or socket availability.
- 💬 **Natural Language**: Just ask "Find a cafe in Xinyi with good wifi".

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Google API Key (Gemini)

### Installation
1. Clone the repo.
2. Create `.env` file:
   ```bash
   GOOGLE_API_KEY=your_api_key_here
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Run Locally (Web UI)
```bash
make dev
# or
adk web tw_cafe/agent.py
```
Open browser at http://localhost:8000.

### Run with Docker
```bash
make build
make run
```

## 🛠 Tech Stack
- **Framework**: Google ADK (Agent Development Kit)
- **Model**: Gemini 2.0 Flash
- **Data**: Cafe Nomad API

## 📝 License
MIT
