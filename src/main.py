from agents.researcher_agent import ResearcherAgent
from agents.data_analysis_agent import DataAnalysisAgent
from agents.summarize_agent import SummarizeAgent

def run_research_summaries(topic: str) -> dict:
    raw_data = ResearcherAgent().collect_data(topic)
    clean_data = DataAnalysisAgent().process_data(raw_data)
    summarized_data = SummarizeAgent().summarize(clean_data)
    return summarized_data
