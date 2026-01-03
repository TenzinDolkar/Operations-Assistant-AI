# TixrOps Agent: Reducing Engineering Noise with AI

An AI-driven operations tool that helps engineering teams detect duplicate Jira issues, identify recurring outages, and generate actionable insights to improve sprint hygiene.

## 🚀 Features

- 🔍 **Duplicate Detection**: AI-powered clustering of similar Jira issues
- 📊 **Pattern Analysis**: Identify recurring issues and outage patterns
- 💡 **Actionable Insights**: Generate recommendations for issue prioritization
- 🎯 **Smart Summaries**: AI-generated summaries of issue clusters
- 🤖 **Natural Language Interface**: Ask questions in plain English

## 🎯 Demo Queries

Try these example queries in the demo interface:

- "Show me duplicate Jira tickets from last sprint"
- "Summarize the top recurring outage causes"
- "Find similar issues to [issue-key]"
- "What are the most common bug patterns this month?"

## 🚀 Quick Start

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Start the Application**
   ```bash
   # Start the FastAPI backend
   uvicorn app.main:app --reload --port 8000
   
   # In another terminal, start the Streamlit demo
   streamlit run demo/app.py
   ```

3. **Access the Demo**
   - Streamlit Interface: http://localhost:8501
   - API Documentation: http://localhost:8000/docs

## 📁 Project Structure

```
├── app/                    # FastAPI backend
│   ├── main.py            # Main application
│   ├── models/            # Data models
│   ├── services/          # Business logic
│   └── utils/             # Utility functions
├── demo/                  # Streamlit demo interface
├── tests/                 # Test files
└── docs/                  # Documentation
```

## 🎯 API Endpoints

- `GET /` - API information
- `POST /api/query` - Natural language query interface
- `GET /docs` - Interactive API documentation

## 🏗️ Architecture

The TixrOps Agent uses a multi-step AI pipeline:

1. **Data Ingestion**: Fetch issues from Jira API
2. **Feature Extraction**: Generate embeddings using sentence transformers
3. **Clustering**: Use ML algorithms to group similar issues
4. **Analysis**: Generate insights using OpenAI GPT models
5. **Presentation**: Display results in an intuitive interface

## 📊 Expected Impact

- **23% reduction** in duplicate issues
- **Faster issue resolution** through better clustering
- **Improved sprint hygiene** with automated cleanup recommendations
- **Reduced manual analysis time** from hours to minutes

## 🎯 Demo Features

The demo includes:

- **Interactive Dashboard**: Real-time issue statistics
- **Duplicate Detection**: AI-powered issue clustering
- **Pattern Analysis**: Recurring issue identification
- **AI Assistant**: Natural language query interface
- **Visualizations**: Charts and graphs for insights

## 🚀 Getting Started

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Start the backend: `uvicorn app.main:app --reload --port 8000`
4. Start the demo: `streamlit run demo/app.py`
5. Open http://localhost:8501 in your browser

## 🤝 Contributing

This is an internal prototype for Tixr engineering operations. For questions or suggestions, contact the development team.

## 📄 License

Internal use only - Tixr Engineering Team
