import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

from main import run_research_summaries
import streamlit as st

# Page configuration
st.set_page_config(
    page_title="Research Summarizer",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS for enhanced styling with dark mode support
st.markdown("""
    <style>
    /* Main header - adapts to theme */
    .main-header {
        font-size: 2.5rem;
        font-weight: 700;
        text-align: center;
        margin-bottom: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Source card - theme aware */
    .source-card {
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #667eea;
        margin-bottom: 1.5rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
    
    /* Summary text - theme aware */
    .summary-text {
        line-height: 1.8;
        font-size: 1rem;
    }
    
    /* Source title - theme aware */
    .source-title {
        font-weight: 600;
        margin-bottom: 0.5rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Topic display - theme aware */
    .topic-display {
        padding: 1rem;
        border-radius: 8px;
        margin-bottom: 1.5rem;
        border-left: 4px solid #667eea;
    }
    
    /* Dark mode specific adjustments */
    @media (prefers-color-scheme: dark) {
        .main-header {
            background: linear-gradient(135deg, #8b9dc3 0%, #a8c0d1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .source-title {
            background: linear-gradient(135deg, #8b9dc3 0%, #a8c0d1 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
    }
    
    /* Streamlit dark mode class detection */
    .stApp[data-theme="dark"] .main-header {
        background: linear-gradient(135deg, #8b9dc3 0%, #a8c0d1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    .stApp[data-theme="dark"] .source-title {
        background: linear-gradient(135deg, #8b9dc3 0%, #a8c0d1 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
    }
    
    /* Expander styling for dark mode */
    .stApp[data-theme="dark"] .streamlit-expanderHeader {
        color: #fafafa;
    }
    
    /* Better spacing */
    .stExpander {
        margin-bottom: 1rem;
    }
    
    /* Metric cards styling */
    [data-testid="stMetricValue"] {
        font-size: 1.5rem;
    }
    
    /* Button styling improvements */
    .stDownloadButton > button {
        border-radius: 8px;
    }
    
    /* Summary box dark mode support */
    .stApp[data-theme="dark"] .summary-box {
        background-color: rgba(102, 126, 234, 0.15) !important;
        border-left-color: #8b9dc3 !important;
    }
    
    /* Link styling for dark mode */
    .stApp[data-theme="dark"] a {
        color: #8b9dc3 !important;
    }
    
    .stApp[data-theme="dark"] a:hover {
        color: #a8c0d1 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">📚 Research Summarizer</h1>', unsafe_allow_html=True)
st.markdown('<p style="text-align: center; font-size: 1.1rem; opacity: 0.8;">Multi-Agent System for Intelligent Research Summarization</p>', unsafe_allow_html=True)

# Sidebar for additional options
with st.sidebar:
    st.header("⚙️ About")
    st.markdown("---")
    st.markdown("""
    This tool uses AI agents to:
    - 🔍 Find relevant research sources
    - 🧹 Clean and process data
    - ✨ Generate intelligent summaries
    
    **Powered by:**
    - Tavily API (Research)
    - Groq API (Summarization)
    """)
    st.markdown("---")
    st.markdown("### 💡 Tips")
    st.markdown("""
    - Be specific with your topic
    - Use clear, descriptive keywords
    - Results depend on available sources
    """)

# Main content area
col1, col2 = st.columns([3, 1])

with col1:
    topic = st.text_input(
        "🔎 Enter Research Topic:",
        placeholder="e.g., The Impact of Artificial Intelligence in Education",
        help="Enter any research topic you want to explore"
    )

with col2:
    st.markdown("<br>", unsafe_allow_html=True)  # Spacing
    generate_btn = st.button("🚀 Generate Summaries", type="primary", use_container_width=True)

if generate_btn:
    if topic.strip() == "":
        st.warning("⚠️ Please enter a research topic to continue.")
    else:
        # Progress tracking
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        status_text.info("🔄 Collecting research sources...")
        progress_bar.progress(20)
        
        try:
            result = run_research_summaries(topic)
            progress_bar.progress(100)
            status_text.empty()
            progress_bar.empty()
            
            if result.get("source_summaries"):
                num_sources = len(result["source_summaries"])
                
                # Success message with topic
                st.success(f"✅ Found {num_sources} source{'s' if num_sources != 1 else ''} for: **{result['topic']}**")
                st.markdown("---")
                
                # Sources display with improved styling
                for idx, source_summary in enumerate(result["source_summaries"], 1):
                    # Create a card-like container for each source
                    with st.container():
                        # Source header with badge
                        header_col1, header_col2 = st.columns([5, 1])
                        
                        with header_col1:
                            st.markdown(f'<h3 style="margin-bottom: 0.5rem; font-size: 1.3rem;">{source_summary["title"]}</h3>', unsafe_allow_html=True)
                        
                        with header_col2:
                            st.markdown(
                                f'<div style="text-align: right; margin-top: 0.5rem;">'
                                f'<span style="background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); '
                                f'color: white; padding: 0.4rem 1rem; border-radius: 20px; '
                                f'font-size: 0.85rem; font-weight: 600;">#{idx}</span></div>',
                                unsafe_allow_html=True
                            )
                        
                        # URL with better styling
                        if source_summary.get("url"):
                            st.markdown(
                                f'<div style="margin-bottom: 1rem;">'
                                f'<a href="{source_summary["url"]}" target="_blank" '
                                f'style="text-decoration: none; color: #667eea; font-size: 0.9rem;">'
                                f'🔗 {source_summary["url"][:60]}{"..." if len(source_summary["url"]) > 60 else ""}'
                                f'</a></div>',
                                unsafe_allow_html=True
                            )
                        
                        # Summary content in a styled box
                        st.markdown(
                            f'<div class="summary-box" style="background-color: rgba(102, 126, 234, 0.05); '
                            f'padding: 1.5rem; border-radius: 10px; border-left: 4px solid #667eea; '
                            f'margin: 1rem 0; line-height: 1.8;">'
                            f'<p style="margin: 0; font-size: 1rem;">{source_summary["summary"]}</p>'
                            f'</div>',
                            unsafe_allow_html=True
                        )
                        
                        # Action button
                        if st.button("📋 Copy Summary", key=f"copy_{idx}", use_container_width=False):
                            st.code(source_summary["summary"], language=None)
                            st.success("✅ Summary copied! (Select and copy from code block above)")
                        
                        # Divider between sources (except last one)
                        if idx < num_sources:
                            st.markdown("<br>", unsafe_allow_html=True)
                            st.markdown("---")
                            st.markdown("<br>", unsafe_allow_html=True)
                
                # Export section with improved styling
                st.markdown("<br>", unsafe_allow_html=True)
                st.markdown("---")
                st.markdown("### 💾 Export Your Research")
                st.markdown("Download your summaries in your preferred format:")
                st.markdown("<br>", unsafe_allow_html=True)
                export_col1, export_col2, export_col3 = st.columns(3)
                
                with export_col1:
                    # Generate markdown export
                    markdown_content = f"# Research Summary: {result['topic']}\n\n"
                    markdown_content += f"**Total Sources:** {num_sources}\n\n"
                    markdown_content += "---\n\n"
                    
                    for idx, source in enumerate(result["source_summaries"], 1):
                        markdown_content += f"## Source {idx}: {source['title']}\n\n"
                        if source.get("url"):
                            markdown_content += f"**URL:** {source['url']}\n\n"
                        markdown_content += f"**Summary:**\n{source['summary']}\n\n"
                        markdown_content += "---\n\n"
                    
                    st.download_button(
                        label="📄 Download as Markdown",
                        data=markdown_content,
                        file_name=f"research_summary_{result['topic'].replace(' ', '_')[:30]}.md",
                        mime="text/markdown",
                        use_container_width=True
                    )
                
                with export_col2:
                    # Generate text export
                    text_content = f"Research Summary: {result['topic']}\n"
                    text_content += f"{'='*50}\n\n"
                    text_content += f"Total Sources: {num_sources}\n\n"
                    text_content += f"{'='*50}\n\n"
                    
                    for idx, source in enumerate(result["source_summaries"], 1):
                        text_content += f"\nSource {idx}: {source['title']}\n"
                        text_content += f"{'-'*50}\n"
                        if source.get("url"):
                            text_content += f"URL: {source['url']}\n\n"
                        text_content += f"Summary:\n{source['summary']}\n\n"
                        text_content += f"{'='*50}\n\n"
                    
                    st.download_button(
                        label="📝 Download as Text",
                        data=text_content,
                        file_name=f"research_summary_{result['topic'].replace(' ', '_')[:30]}.txt",
                        mime="text/plain",
                        use_container_width=True
                    )
                
                with export_col3:
                    # Show JSON option
                    import json
                    json_content = json.dumps(result, indent=2)
                    st.download_button(
                        label="📊 Download as JSON",
                        data=json_content,
                        file_name=f"research_summary_{result['topic'].replace(' ', '_')[:30]}.json",
                        mime="application/json",
                        use_container_width=True
                    )
                
                # Final success message
                st.markdown("<br>", unsafe_allow_html=True)
                
            else:
                st.error("❌ No sources found for this topic. Please try:")
                st.markdown("""
                - Using different keywords
                - Being more specific or more general
                - Checking your internet connection
                - Verifying API keys are configured correctly
                """)
                
        except Exception as e:
            progress_bar.empty()
            status_text.empty()
            st.error(f"❌ An error occurred: {str(e)}")
            st.info("Please check your API keys and try again.")

# Footer with theme-aware styling
st.markdown("---")
st.markdown(
    '<div style="text-align: center; padding: 2rem; opacity: 0.7;">'
    'Made with ❤️ using Streamlit, Tavily API, and Groq API'
    '</div>',
    unsafe_allow_html=True
)
