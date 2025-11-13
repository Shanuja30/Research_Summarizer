# 📚 Research Summarizer

A multi-agent system for intelligent research summarization using AI. This tool automatically finds relevant research sources, processes them, and generates concise summaries for each source.

## ✨ Features

- 🔍 **Automated Research Discovery**: Uses Tavily API to find relevant sources for any research topic
- 🧹 **Data Processing**: Automatically cleans and filters collected data
- ✨ **AI-Powered Summarization**: Generates intelligent summaries for each source using Groq LLM
- 🎨 **Modern UI**: Beautiful Streamlit interface with dark mode support
- 💾 **Export Options**: Download summaries as Markdown, Text, or JSON
- 📋 **Copy Functionality**: Easy copy-to-clipboard for individual summaries

## 🏗️ Architecture

The system uses a multi-agent architecture:

1. **ResearcherAgent**: Finds and collects research sources using Tavily API
2. **DataAnalysisAgent**: Cleans and filters the collected data
3. **SummarizeAgent**: Generates AI-powered summaries for each source using Groq API

See [ARCHITECTURE.md](ARCHITECTURE.md) and [WORKFLOW.md](WORKFLOW.md) for detailed documentation.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Tavily API key ([Get one here](https://tavily.com))
- Groq API key ([Get one here](https://groq.com))

### Installation

1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/Research_summarizer.git
cd Research_summarizer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install streamlit requests python-dotenv
```

4. Create a `.env` file in the root directory:
```env
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

5. Run the application:
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## 📖 Usage

1. Enter a research topic in the input field
2. Click "🚀 Generate Summaries"
3. Wait for the system to collect and summarize sources
4. Review the summaries for each source
5. Export or copy summaries as needed

## 🛠️ Technology Stack

- **Frontend**: Streamlit
- **Backend**: Python 3.x
- **APIs**:
  - [Tavily API](https://tavily.com) - Research and web search
  - [Groq API](https://groq.com) - LLM for summarization
- **Libraries**:
  - `requests` - HTTP API calls
  - `python-dotenv` - Environment variable management
  - `streamlit` - Web framework

## 📁 Project Structure

```
Research_summarizer/
├── app.py                 # Streamlit UI
├── src/
│   ├── main.py           # Main orchestrator
│   ├── agents/
│   │   ├── researcher_agent.py    # Source discovery
│   │   ├── data_analysis_agent.py # Data cleaning
│   │   └── summarize_agent.py    # AI summarization
│   └── utils/
│       └── env_config.py  # Configuration
├── ARCHITECTURE.md        # Architecture documentation
├── WORKFLOW.md           # Workflow diagrams
└── README.md             # This file
```

## 🔧 Configuration

The application uses environment variables for API keys. Create a `.env` file:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

## 📝 Example Topics

- "The Impact of Artificial Intelligence in Education"
- "Climate Change Effects on Ocean Ecosystems"
- "Remote Work Trends Post-Pandemic"
- "CRISPR Gene Editing Technology"
- "Social Media Impact on Mental Health"

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- Tavily for research API
- Groq for LLM API
- Streamlit for the web framework

## 📧 Contact

For questions or suggestions, please open an issue on GitHub.
