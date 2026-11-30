# 📊 FinSight Engine
### AI-Powered Financial Analytics & Intelligent Decision Support

<p align="center">
  <strong>Transforming Financial Data into Actionable Intelligence.</strong>
</p>

<p align="center">
  <img src="assets/finsight-banner.png" alt="FinSight Engine Banner" width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-Framework-FF4B4B?logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Google-Gemini-4285F4?logo=google&logoColor=white">
  <img src="https://img.shields.io/badge/AI-Generative%20AI-purple">
  <img src="https://img.shields.io/badge/Protocol-MCP-green">
  <img src="https://img.shields.io/badge/Status-Active-success">
</p>

---

## 🌟 Overview

**FinSight Engine** is an AI-powered financial analytics platform designed to transform raw financial datasets into meaningful visual insights and intelligent decision support.

Built using Python, Streamlit, and Google's Gemini API, the platform automates the process of financial data exploration, dashboard generation, and AI-assisted analysis.

Instead of manually processing spreadsheets and interpreting complex financial records, users can upload datasets and obtain interactive visualizations, financial metrics, statistical summaries, and contextual AI-generated insights through a unified analytics workspace.

The project also includes a standalone **Model Context Protocol (MCP) server component**, exploring structured integration between AI systems and external analytical tools.

## 🎯 Problem Statement

Financial data often exists in large spreadsheets and structured files that require significant manual effort to process, visualize, and interpret.

FinSight Engine addresses this challenge by bringing together:

- Automated data processing
- Interactive financial dashboards
- Statistical analysis
- Generative AI-powered interpretation
- Data-driven decision support

The objective is to make financial analytics more accessible, efficient, and intelligent.

---

## ✨ Key Features

### 1. 📂 Multi-Format Data Upload
- Upload financial datasets in CSV, Excel, and JSON formats.
- Automatically read and process structured data.
- Handle missing and redundant records through data-cleaning operations.
- Identify numerical and categorical attributes.

### 2. 📊 Automated Financial Dashboards
- Generate financial summaries from uploaded datasets.
- Calculate key financial indicators such as revenue, expenses, profit, and profit margin.
- Visualize financial trends and category distributions.
- Compare revenue and expenses through interactive charts.

### 3. 🤖 Gemini-Powered AI Insights
- Integrated Google Gemini API for natural-language financial analysis.
- Ask questions about uploaded financial datasets.
- Generate contextual explanations grounded in dataset summaries and sample records.
- Identify important observations, potential risks, and practical next steps.

### 4. 📈 Financial Analytics
- Revenue and expense analysis.
- Profitability assessment.
- Category-wise financial breakdowns.
- Time-based trend visualization.
- Customizable financial column mapping.

### 5. 🔍 Interactive Data Explorer
- Inspect uploaded datasets.
- View record counts, column information, and missing-value statistics.
- Explore descriptive statistical summaries.
- Export cleaned datasets into CSV format.

### 6. 🔗 MCP Server Component
- Includes a separate Python-based MCP server component.
- Explores the Model Context Protocol for structured AI-to-tool communication.
- Designed as an extension point for future integration with the financial analytics workflow.

---

## 🖥️ Application Preview

### Financial Analytics Dashboard

<p align="center">
  <img src="assets/dashboard.png" width="100%" alt="FinSight Engine Financial Dashboard">
</p>

### AI-Powered Financial Insights

<p align="center">
  <img src="assets/ai-insights.png" width="100%" alt="FinSight Engine AI Insights">
</p>

### Data Explorer

<p align="center">
  <img src="assets/data-explorer.png" width="100%" alt="FinSight Engine Data Explorer">
</p>

---

## 🧠 System Architecture

FinSight Engine follows a data-to-intelligence workflow that combines data processing, financial analytics, visualization, and generative AI.

```mermaid
flowchart TD
    A["📂 Financial Dataset Upload"] --> B["CSV / Excel / JSON"]
    B --> C["Data Ingestion & Cleaning"]
    C --> D["Pandas Data Processing"]
    D --> E["Financial Analytics Engine"]
    E --> F["Financial Metrics & Statistics"]
    E --> G["Interactive Dashboard"]
    F --> H["AI Insights Layer"]
    H --> I["Google Gemini API"]
    I --> J["Contextual Financial Analysis"]
    J --> K["Actionable Insights & Recommendations"]
    G --> L["Streamlit Interface"]
    K --> L

    M["Standalone MCP Server"] -.-> N["Future MCP Client Integration"]
```

### Workflow Explanation

| Stage | Description |
|---|---|
| Data Ingestion | Accepts structured financial datasets. |
| Preprocessing | Cleans and prepares data for analysis. |
| Analytics Engine | Extracts financial metrics and statistical information. |
| Visualization | Generates interactive financial charts and dashboards. |
| AI Intelligence | Uses Gemini to interpret dataset context and answer questions. |
| Decision Support | Presents observations, risks, and suggested next steps. |

*Note: The MCP server is currently maintained separately and is not yet connected to the Streamlit application's AI workflow.*

---

## 🛠️ Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend & Dashboard | Streamlit |
| Generative AI | Google Gemini API |
| AI Integration Architecture | Model Context Protocol (MCP) |
| Data Processing | Pandas, NumPy |
| Data Visualization | Plotly |
| Excel Processing | OpenPyXL |
| Environment Management | Python Virtual Environment, python-dotenv |
| Development Tools | VS Code |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
finsight-engine/
│
├── app.py
│   └── Main Streamlit application,
│       financial analytics and dashboard
│
├── mcp_server.py
│   └── Standalone MCP server component
│
├── requirements.txt
│   └── Project dependencies
│
├── .gitignore
│   └── Excluded files and sensitive configurations
│
├── README.md
│   └── Project documentation
│
└── assets/
    ├── finsight-banner.png
    ├── dashboard.png
    ├── ai-insights.png
    └── data-explorer.png
```

---

## ⚙️ Installation & Setup

Follow these steps to run FinSight Engine locally.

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

Activate the environment on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Google Gemini API

Obtain a Gemini API key and create a `.env` file in the root directory.

Add the following configuration:

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=gemini-2.5-flash
```

Replace the placeholder with your actual API key.

**Security:** Never upload your `.env` file or expose your API credentials in the repository.

### 6. Launch the Application

```bash
python -m streamlit run app.py
```

Open the local URL displayed in your terminal to access the FinSight Engine dashboard.

---

## 📊 Application Modules

| Module | Functionality |
|---|---|
| Overview | Financial workspace and dataset upload |
| Financial Analytics | Financial metrics, trends, and visualizations |
| AI Insights | Gemini-powered financial question answering |
| Data Explorer | Dataset inspection, statistical summaries, and CSV export |
| MCP Server | Separate MCP server component for future tool integration |

---

## 🔮 Future Enhancements

- Full MCP client integration with the financial analytics application.
- Predictive financial forecasting using machine learning.
- Advanced anomaly detection and financial risk analysis.
- Real-time financial data integration.
- Expanded database connectivity.
- Personalized AI-powered financial decision support.

---

## 👩‍💻 Developer

**Asritha Gunturu**

B.Tech – Computer Science and Engineering  
Specialization: Artificial Intelligence and Machine Learning

[![GitHub](https://img.shields.io/badge/GitHub-Asritha--7788-black?logo=github)](https://github.com/Asritha-7788)

---

<p align="center">
  <strong>FinSight Engine</strong>
  <br>
  <i>From Financial Data to Intelligent Decisions.</i>
</p>
