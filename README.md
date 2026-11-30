# 📊 FinSight Engine
### AI-Powered Financial Analytics & Intelligent Decision Intelligence

**Transform raw financial data into actionable intelligence with Generative AI.**

FinSight Engine is a GenAI-powered financial analytics platform that transforms structured datasets into interactive dashboards, automated insights, and intelligent financial recommendations. Powered by **Google Gemini and the Model Context Protocol (MCP)**, the system combines data analytics, visualization, and AI-driven reasoning to simplify financial analysis and support data-informed decision-making.

---

## 🚀 Overview

Traditional financial analysis often involves manually processing datasets, building visualizations, identifying trends, and interpreting results. FinSight Engine streamlines this workflow through an intelligent analytics pipeline.

Users can upload financial datasets in multiple formats, explore automatically generated visualizations, and interact with an AI-powered analysis system to uncover meaningful patterns, trends, anomalies, and potential financial insights.

## ✨ Key Features

- **Multi-Format Data Ingestion:** Supports CSV, Excel, and JSON datasets, with database connectivity where configured.
- **Automated Dashboard Generation:** Converts uploaded datasets into meaningful visualizations and interactive analytical dashboards.
- **AI-Powered Insights:** Uses Google Gemini to interpret analytical results and generate contextual explanations.
- **Intelligent Financial Recommendations:** Generates data-driven recommendations based on identified trends and financial patterns.
- **MCP Integration:** Incorporates the Model Context Protocol to facilitate structured interaction between AI capabilities and analytical tools.
- **Dynamic Data Analysis:** Processes datasets to identify key metrics, correlations, distributions, and trends.
- **Interactive Analytics Experience:** Combines data exploration, visualization, and conversational AI within a unified interface.

## 🧠 System Architecture

FinSight Engine follows an integrated data-to-intelligence workflow:

1. **Data Input:** Users upload financial datasets in supported formats.
2. **Data Processing:** Python-based processing handles data ingestion, cleaning, and analytical preparation.
3. **Analytics Engine:** Extracts relevant metrics, statistical patterns, and trends from the processed data.
4. **Dashboard Generation:** Transforms analytical outputs into interactive visual representations.
5. **AI Intelligence Layer:** Google Gemini interprets the analytical context and generates natural-language insights.
6. **MCP Integration:** Connects AI reasoning with structured analytical capabilities and tools.
7. **Decision Support:** Presents insights and recommendations through an interactive dashboard.

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend & Dashboard | Streamlit |
| Generative AI | Google Gemini API |
| AI Integration | Model Context Protocol (MCP) |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly / supported visualization libraries |
| Data Formats | CSV, Excel, JSON |
| Development Environment | VS Code, Python Virtual Environment |
| Version Control | Git, GitHub |

## 📂 Project Structure

```text
finsight-engine/
│
├── app.py                 # Main application and dashboard
├── mcp_server.py          # MCP server and tool integration
├── requirements.txt       # Project dependencies
├── .gitignore             # Excluded files and configurations
├── README.md              # Project documentation
│
├── data/                  # Sample datasets (if included)
├── assets/                # Application assets (if included)
└── utils/                 # Supporting modules (if included)
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Asritha-7788/finsight-engine.git
```

### 2. Navigate to the Project Directory

```bash
cd finsight-engine
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API Key

Create a `.env` file in the project root and configure your Gemini API key using the environment variable expected by the application.

```env
GEMINI_API_KEY=your_api_key_here
```

Keep your API key private. Never commit your `.env` file to GitHub.

### 6. Run the Application

```bash
python -m streamlit run app.py
```

The application will be accessible through the local URL displayed in your terminal.

## 🎯 Project Objectives

- Automate repetitive financial data analysis workflows.
- Reduce the effort required to create meaningful analytical dashboards.
- Bridge the gap between raw financial data and understandable business insights.
- Leverage Generative AI to make financial analytics more accessible and interactive.
- Explore the integration of LLMs and MCP for intelligent, tool-assisted data analysis.

## 🔮 Future Enhancements

- Advanced predictive analytics and financial forecasting.
- Real-time financial data integration.
- Expanded database connectivity.
- AI-powered anomaly detection and risk assessment.
- Personalized financial intelligence and decision-support workflows.

## 👩‍💻 Developer

**Asritha Gunturu**

B.Tech – Computer Science and Engineering (Artificial Intelligence and Machine Learning)

- GitHub: [Asritha-7788](https://github.com/Asritha-7788)

---

*FinSight Engine — From Financial Data to Intelligent Decisions.*
