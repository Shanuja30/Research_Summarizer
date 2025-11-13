# Research Summarizer - Architecture & Workflow

## System Overview

The Research Summarizer is a multi-agent system that automatically finds, processes, and summarizes research sources on any given topic. It uses Tavily API for research discovery and Groq API for AI-powered summarization.

---

## Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Streamlit UI Layer                       │
│  (app.py) - User Interface for Topic Input & Results Display    │
└────────────────────────────┬────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│                      Main Orchestrator                          │
│  (src/main.py) - Coordinates Agent Workflow                    │
└────────────────────────────┬────────────────────────────────────┘
                              │
                              ▼
        ┌─────────────────────┴─────────────────────┐
        │                                           │
        ▼                                           ▼
┌──────────────────┐                      ┌──────────────────┐
│  Agent Layer     │                      │  External APIs   │
│  (Multi-Agent)   │                      │                  │
└──────────────────┘                      └──────────────────┘
        │                                           │
        │                                           │
┌───────┴──────────┬──────────────┬───────────────┴──────────────┐
│                  │              │                              │
▼                  ▼              ▼                              ▼
┌──────────────┐  ┌──────────┐  ┌──────────────┐  ┌──────────────┐
│ Researcher   │  │  Data    │  │  Summarize   │  │   Tavily     │
│   Agent      │──│ Analysis │──│    Agent     │  │     API      │
│              │  │  Agent   │  │              │  │              │
└──────┬───────┘  └──────────┘  └──────┬───────┘  └──────────────┘
       │                                │
       │                                │
       └────────────────┬───────────────┘
                        │
                        ▼
                ┌──────────────┐
                │    Groq      │
                │     API      │
                └──────────────┘
```

---

## Component Details

### 1. **User Interface Layer** (`app.py`)
- **Technology**: Streamlit
- **Purpose**: Provides web-based interface for users
- **Responsibilities**:
  - Accept user input (research topic)
  - Display results in organized format
  - Show source summaries with titles and URLs

### 2. **Main Orchestrator** (`src/main.py`)
- **Function**: `run_research_summaries(topic: str) -> dict`
- **Purpose**: Coordinates the multi-agent workflow
- **Flow**:
  1. Calls ResearcherAgent to collect data
  2. Passes data to DataAnalysisAgent for cleaning
  3. Sends cleaned data to SummarizeAgent
  4. Returns structured results

### 3. **Agent Layer** (`src/agents/`)

#### 3.1 ResearcherAgent (`researcher_agent.py`)
- **Purpose**: Find and collect research sources
- **External API**: Tavily Search API
- **Input**: Research topic (string)
- **Output**: Dictionary with topic and sources array
- **Process**:
  ```
  Topic → Tavily API → Multiple Sources → Structured Data
  ```
- **Data Structure**:
  ```python
  {
    "topic": "AI in Education",
    "sources": [
      {
        "title": "Source Title",
        "url": "https://example.com",
        "content": "Full content text..."
      },
      ...
    ]
  }
  ```

#### 3.2 DataAnalysisAgent (`data_analysis_agent.py`)
- **Purpose**: Clean and filter collected data
- **Input**: Raw sources from ResearcherAgent
- **Output**: Cleaned sources (non-empty content only)
- **Process**:
  ```
  Raw Sources → Filter Empty Content → Cleaned Sources
  ```

#### 3.3 SummarizeAgent (`summarize_agent.py`)
- **Purpose**: Generate AI-powered summaries for each source
- **External API**: Groq LLM API
- **Input**: Cleaned sources with content
- **Output**: Summaries for each source
- **Process**:
  ```
  For each source:
    Source Content → Groq API → AI Summary
  ```
- **Data Structure**:
  ```python
  {
    "topic": "AI in Education",
    "source_summaries": [
      {
        "title": "Source Title",
        "url": "https://example.com",
        "summary": "AI-generated summary..."
      },
      ...
    ]
  }
  ```

### 4. **Configuration Layer** (`src/utils/env_config.py`)
- **Purpose**: Manage environment variables and API keys
- **Variables**:
  - `GROQ_API_KEY`: For Groq LLM API
  - `TAVILY_API_KEY`: For Tavily Search API

---

## Workflow Sequence

### Step-by-Step Process Flow

```
1. USER INPUT
   └─> User enters research topic in Streamlit UI
       │
       ▼
2. ORCHESTRATION
   └─> main.py receives topic
       │
       ▼
3. RESEARCH PHASE (ResearcherAgent)
   └─> Sends topic to Tavily Search API
       │
       ├─> API searches web for relevant sources
       │
       └─> Returns: Multiple sources with titles, URLs, content
       │
       ▼
4. DATA CLEANING PHASE (DataAnalysisAgent)
   └─> Filters out empty/invalid sources
       │
       └─> Returns: Cleaned sources array
       │
       ▼
5. SUMMARIZATION PHASE (SummarizeAgent)
   └─> For each source:
       │
       ├─> Sends source content to Groq LLM API
       │
       ├─> AI generates concise summary
       │
       └─> Collects all summaries
       │
       ▼
6. RESULT AGGREGATION
   └─> Combines all source summaries
       │
       └─> Returns structured dictionary
       │
       ▼
7. UI DISPLAY
   └─> Streamlit displays:
       ├─> Topic name
       ├─> Number of sources found
       └─> For each source:
           ├─> Source title
           ├─> Source URL
           └─> AI-generated summary
```

---

## Data Flow Diagram

```
┌─────────────┐
│   Topic     │
│  (String)   │
└──────┬──────┘
       │
       ▼
┌─────────────────────────────────────┐
│   ResearcherAgent                    │
│   Input: topic (str)                 │
│   API: Tavily Search                 │
│   Output: {topic, sources[]}         │
└──────┬───────────────────────────────┘
       │
       │ sources[] = [
       │   {title, url, content},
       │   {title, url, content},
       │   ...
       │ ]
       │
       ▼
┌─────────────────────────────────────┐
│   DataAnalysisAgent                  │
│   Input: {topic, sources[]}          │
│   Process: Filter empty content      │
│   Output: {topic, sources[]}         │
└──────┬───────────────────────────────┘
       │
       │ cleaned sources[]
       │
       ▼
┌─────────────────────────────────────┐
│   SummarizeAgent                     │
│   Input: {topic, sources[]}          │
│   API: Groq LLM (per source)        │
│   Output: {topic, source_summaries[]}│
└──────┬───────────────────────────────┘
       │
       │ source_summaries[] = [
       │   {title, url, summary},
       │   {title, url, summary},
       │   ...
       │ ]
       │
       ▼
┌─────────────────────────────────────┐
│   Streamlit UI                      │
│   Display formatted results          │
└─────────────────────────────────────┘
```

---

## API Integration Details

### Tavily Search API
- **Endpoint**: `https://api.tavily.com/search`
- **Method**: POST
- **Authentication**: API key in request body
- **Request Format**:
  ```json
  {
    "api_key": "your_key",
    "query": "research topic",
    "search_depth": "basic",
    "max_results": 5
  }
  ```
- **Response Format**:
  ```json
  {
    "results": [
      {
        "title": "Article Title",
        "url": "https://...",
        "content": "Article content..."
      }
    ]
  }
  ```

### Groq LLM API
- **Endpoint**: `https://api.groq.com/openai/v1/chat/completions`
- **Method**: POST
- **Authentication**: Bearer token in header
- **Request Format**:
  ```json
  {
    "model": "llama-3.1-8b-instant",
    "messages": [
      {"role": "system", "content": "..."},
      {"role": "user", "content": "..."}
    ],
    "temperature": 0.7,
    "max_tokens": 500
  }
  ```
- **Response Format**:
  ```json
  {
    "choices": [{
      "message": {
        "content": "Generated summary..."
      }
    }]
  }
  ```

---

## Error Handling Strategy

1. **API Failures**:
   - ResearcherAgent: Returns empty sources array
   - SummarizeAgent: Falls back to truncated content (first 300 chars)

2. **Empty Results**:
   - DataAnalysisAgent filters out empty content
   - UI displays warning if no sources found

3. **Network Issues**:
   - Try-except blocks catch exceptions
   - Graceful degradation with fallback content

---

## Technology Stack

- **Frontend**: Streamlit (Python web framework)
- **Backend**: Python 3.x
- **APIs**:
  - Tavily: Web search and research
  - Groq: LLM for summarization
- **Libraries**:
  - `requests`: HTTP API calls
  - `python-dotenv`: Environment variable management
  - `streamlit`: UI framework

---

## File Structure

```
Research_summarizer/
├── app.py                          # Streamlit UI
├── src/
│   ├── main.py                     # Main orchestrator
│   ├── agents/
│   │   ├── researcher_agent.py    # Source discovery
│   │   ├── data_analysis_agent.py  # Data cleaning
│   │   └── summarize_agent.py     # AI summarization
│   └── utils/
│       └── env_config.py           # Configuration
└── .env                            # API keys (not in repo)
```

---

## Future Enhancements

1. **Additional Agents**:
   - ReviewAgent: Fact-checking and validation
   - WritingAgent: Generate reports from summaries

2. **Features**:
   - Export summaries to PDF/Markdown
   - Save search history
   - Customizable summary length
   - Source credibility scoring

3. **Performance**:
   - Parallel API calls for faster processing
   - Caching for repeated queries
   - Rate limiting and retry logic

