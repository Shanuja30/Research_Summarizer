class DataAnalysisAgent:
    def process_data(self, raw_data: dict):
        print("Analyzing and cleaning data...")
        # Filter sources with non-empty content
        cleaned_sources = [
            source for source in raw_data.get("sources", [])
            if source.get("content", "").strip() != ""
        ]
        return {"topic": raw_data["topic"], "sources": cleaned_sources}
