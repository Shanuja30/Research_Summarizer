# Research Summarizer - Workflow Diagram

## Simple Workflow Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    USER INTERFACE (Streamlit)                │
│                                                              │
│  User enters topic → Click "Generate Summaries"             │
└────────────────────────────┬────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────┐
│                    MAIN ORCHESTRATOR                         │
│                    (main.py)                                │
│                                                              │
│  run_research_summaries(topic)                              │
└────────────────────────────┬────────────────────────────────┘
                              │
                              ▼
                    ┌─────────┴─────────┐
                    │                   │
                    ▼                   ▼
        ┌──────────────────┐   ┌──────────────────┐
        │  STEP 1:         │   │  STEP 2:         │
        │  RESEARCH        │   │  CLEAN DATA      │
        │                  │   │                  │
        │  ResearcherAgent │──▶│ DataAnalysisAgent│
        │                  │   │                  │
        │  Uses: Tavily    │   │  Filters empty   │
        │  API             │   │  content         │
        └──────────────────┘   └────────┬─────────┘
                                         │
                                         ▼
                              ┌──────────────────┐
                              │  STEP 3:         │
                              │  SUMMARIZE       │
                              │                  │
                              │  SummarizeAgent  │
                              │                  │
                              │  Uses: Groq API  │
                              │  (per source)    │
                              └────────┬─────────┘
                                       │
                                       ▼
                              ┌──────────────────┐
                              │  STEP 4:         │
                              │  DISPLAY         │
                              │                  │
                              │  Streamlit UI    │
                              │  Shows summaries │
                              └──────────────────┘
```

## Detailed Agent Workflow

### Phase 1: Research Collection
```
ResearcherAgent.collect_data(topic)
    │
    ├─> Prepare API request to Tavily
    │   └─> POST https://api.tavily.com/search
    │       ├─> Query: topic
    │       ├─> Max results: 5
    │       └─> Search depth: basic
    │
    ├─> Receive response
    │   └─> Multiple sources with:
    │       ├─> Title
    │       ├─> URL
    │       └─> Content
    │
    └─> Return: {topic, sources[]}
```

### Phase 2: Data Processing
```
DataAnalysisAgent.process_data(raw_data)
    │
    ├─> Filter sources
    │   └─> Remove sources with empty content
    │
    └─> Return: {topic, sources[]} (cleaned)
```

### Phase 3: Summarization
```
SummarizeAgent.summarize(clean_data)
    │
    ├─> For each source in sources[]:
    │   │
    │   ├─> Prepare Groq API request
    │   │   └─> POST https://api.groq.com/openai/v1/chat/completions
    │   │       ├─> Model: llama-3.1-8b-instant
    │   │       ├─> System prompt: Summarization instructions
    │   │       ├─> User prompt: Source content
    │   │       └─> Max tokens: 500
    │   │
    │   ├─> Receive AI-generated summary
    │   │
    │   └─> Store: {title, url, summary}
    │
    └─> Return: {topic, source_summaries[]}
```

### Phase 4: Result Display
```
Streamlit UI
    │
    ├─> Display topic
    ├─> Display number of sources
    │
    └─> For each source_summary:
        ├─> Display source number
        ├─> Display title
        ├─> Display URL (if available)
        └─> Display summary
```

## Data Transformation Flow

```
Input: "AI in Education"
    │
    ▼
┌─────────────────────────────────────────┐
│ Topic: "AI in Education"                │
│ Sources: []                              │
└─────────────────────────────────────────┘
    │
    ▼ [Tavily API Call]
┌─────────────────────────────────────────┐
│ Topic: "AI in Education"                │
│ Sources: [                               │
│   {title: "...", url: "...", content: "..."},│
│   {title: "...", url: "...", content: "..."},│
│   ...                                    │
│ ]                                       │
└─────────────────────────────────────────┘
    │
    ▼ [Filter Empty Content]
┌─────────────────────────────────────────┐
│ Topic: "AI in Education"                │
│ Sources: [                               │
│   {title: "...", url: "...", content: "..."},│
│   {title: "...", url: "...", content: "..."},│
│   ...                                    │
│ ] (cleaned)                             │
└─────────────────────────────────────────┘
    │
    ▼ [Groq API Calls - One per source]
┌─────────────────────────────────────────┐
│ Topic: "AI in Education"                │
│ Source Summaries: [                      │
│   {title: "...", url: "...", summary: "..."},│
│   {title: "...", url: "...", summary: "..."},│
│   ...                                    │
│ ]                                       │
└─────────────────────────────────────────┘
    │
    ▼ [Display in UI]
User sees formatted summaries
```

## API Call Sequence

```
Time →
│
│ [1] POST Tavily /search
│     └─> Wait for response
│         └─> Receive sources
│
│ [2] Filter sources (local)
│
│ [3] POST Groq /chat/completions (Source 1)
│     └─> Wait for response
│         └─> Receive summary 1
│
│ [4] POST Groq /chat/completions (Source 2)
│     └─> Wait for response
│         └─> Receive summary 2
│
│ [5] POST Groq /chat/completions (Source 3)
│     └─> Wait for response
│         └─> Receive summary 3
│
│ ... (continues for all sources)
│
│ [N] Display all results
```

## Error Handling Flow

```
API Call
    │
    ├─> Success
    │   └─> Process response
    │
    └─> Error
        │
        ├─> Tavily API Error
        │   └─> Return empty sources array
        │       └─> UI shows: "No sources found"
        │
        └─> Groq API Error (per source)
            └─> Fallback to truncated content
                └─> Use first 300 chars as summary
```

