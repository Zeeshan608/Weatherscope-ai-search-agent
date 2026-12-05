<div align="center">

# 🌍 WeatherScope AI

### Live weather and real-time web insights for any country or city, powered by an AI agent

[![Live Demo](https://img.shields.io/badge/🚀_Live_Demo-Open_App-6366F1?style=for-the-badge)](https://weatherscope-ai-search-agent-804.streamlit.app/)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=flat-square&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white)
![Groq](https://img.shields.io/badge/Groq-F55036?style=flat-square)
![OpenWeatherMap](https://img.shields.io/badge/OpenWeatherMap-EB6E4B?style=flat-square)
![Nimble](https://img.shields.io/badge/Nimble-Web_Search-0EA5E9?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

**[🔗 Try the live app → weatherscope-ai-search-agent-804.streamlit.app](https://weatherscope-ai-search-agent-804.streamlit.app/)**

*Created by **Zeeshan Ahmad***

</div>

---

## 📸 Preview

> Add a screenshot of your app here: save it as `docs/screenshot.png` and it will show up below.

![WeatherScope AI Screenshot](docs/screenshot.png)

---

## ✨ Features

- 🤖 **AI agent with tool calling.** A Groq LLM decides on its own whether to fetch weather, search the web, or both.
- 🌦️ **Live weather data.** Temperature, feels like, humidity, wind, pressure, cloudiness, visibility, min/max, sunrise and sunset.
- 🔎 **Real-time web search.** Travel tips, news and current information through the Nimble search API, shown as clickable source cards.
- 🌐 **Works with countries and cities.** Type "Pakistan" and the agent finds the capital and fetches its weather.
- 💎 **Modern dark UI.** Gradient hero, glass-style cards, hover animations, weather emoji icons and a fully responsive layout.
- ⚡ **Quick-start chips.** One-click examples for popular countries.
- 🔐 **Secure by design.** API keys live in `.env` locally and in Streamlit Secrets in the cloud, never in the code.

---

## 🧠 How It Works

```mermaid
flowchart LR
    A[👤 User types a country or city] --> B[🖥️ Streamlit Frontend]
    B --> C[🧠 Groq LLM Agent]
    C -->|needs weather| D[🌦️ OpenWeatherMap API]
    C -->|needs web info| E[🔎 Nimble Search API]
    D --> C
    E --> C
    C --> F[📝 AI Summary + Weather Cards + Source Links]
    F --> B
```

1. The user enters a country or city.
2. The Groq model reads the request and chooses which tools to call (function calling).
3. The tools return live data, and the model writes a short, friendly summary.
4. The app displays the weather dashboard, the AI summary and the web sources.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| **Frontend** | Streamlit with custom CSS |
| **LLM / Agent** | Groq API (tool calling) |
| **Weather data** | OpenWeatherMap API |
| **Web search** | Nimble Search API |
| **Language** | Python 3.10+ |
| **Deployment** | Streamlit Community Cloud |

---

## 📁 Project Structure

```
weatherscope-ai-search-agent/
├── .streamlit/
│   └── config.toml        # Dark theme settings
├── app.py                 # Streamlit frontend
├── agent.py               # Groq agent with tool calling
├── weather_tool.py        # OpenWeatherMap integration
├── search_tool.py         # Nimble web search integration
├── config.py              # Loads API keys (.env or Streamlit secrets)
├── requirements.txt       # Python dependencies
├── .gitignore
└── README.md
```

---

## 🚀 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/weatherscope-ai-search-agent.git
cd weatherscope-ai-search-agent
```

### 2. Create and activate a virtual environment

```bash
python -m venv .venv

# Windows (PowerShell)
.\.venv\Scripts\Activate.ps1

# macOS / Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Add your API keys

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
NIMBLE_API_KEY=your_nimble_api_key
OPENWEATHER_API_KEY=your_openweathermap_api_key
```

| Service | Get a key |
|---|---|
| Groq | https://console.groq.com/keys |
| OpenWeatherMap | https://home.openweathermap.org/api_keys |
| Nimble | https://app.nimbleway.com |

> ⚠️ New OpenWeatherMap keys can take up to a couple of hours to activate.

### 5. Start the app

```bash
streamlit run app.py
```

Open http://localhost:8501 in your browser.

---

## ☁️ Deploy on Streamlit Cloud

1. Push this repository to GitHub.
2. Go to [share.streamlit.io](https://share.streamlit.io) and click **Create app**.
3. Select your repo, branch `main`, and main file `app.py`.
4. Open **Advanced settings → Secrets** and paste:

```toml
GROQ_API_KEY = "your_groq_api_key"
NIMBLE_API_KEY = "your_nimble_api_key"
OPENWEATHER_API_KEY = "your_openweathermap_api_key"
```

5. Click **Deploy**.

---

## 💡 Example Queries

- `Pakistan`
- `Japan`
- `Weather in Paris`
- `Dubai travel tips`

---

## 🗺️ Roadmap

- [ ] 5-day weather forecast
- [ ] Temperature unit toggle (°C / °F)
- [ ] Weather-based clothing and activity suggestions
- [ ] Compare weather between two cities
- [ ] Chat-style conversation history

---

## 🔒 Security

API keys are never committed to this repository. `.env` and `.streamlit/secrets.toml` are listed in `.gitignore`.

---

## 👨‍💻 Author

<div align="center">

### **Zeeshan Ahmad**
*AI & Python Developer*

[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/your-github-username)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/your-linkedin-username)

</div>

Designed and developed by **Zeeshan Ahmad**, as an end-to-end AI agent project covering LLM tool calling, API integration, frontend design and cloud deployment.

Feedback, suggestions and contributions are welcome. Feel free to open an issue or submit a pull request.

---

## 📄 License

This project is licensed under the MIT License. © 2026 Zeeshan Ahmad.

---

<div align="center">

**Built with ❤️ by [Zeeshan Ahmad] using Groq, OpenWeatherMap, Nimble and Streamlit**


</div>
