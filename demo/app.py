import streamlit as st
import requests
import json
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import pandas as pd

# Configure Streamlit page
st.set_page_config(
    page_title="TixrOps Agent",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API Configuration
API_BASE_URL = "http://localhost:8000"

def make_api_request(endpoint, method="GET", data=None):
    """Make API request to the backend"""
    try:
        url = f"{API_BASE_URL}{endpoint}"
        if method == "GET":
            response = requests.get(url, params=data)
        else:
            response = requests.post(url, json=data)
        
        if response.status_code == 200:
            return response.json()
        else:
            st.error(f"API Error: {response.status_code}")
            return None
    except Exception as e:
        st.error(f"Connection Error: {e}")
        return None

def main():
    # Header
    st.markdown(
        """
        <style>
        /* Prefer Montserrat (geometric sans) and similar fonts */
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700;800&display=swap');
        .tixr-banner {
            background: #000; /* black */
            color: #fff; /* white text */
            padding: 24px 28px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center; /* center content */
            text-align: center;      /* center text */
            margin-bottom: 16px;
            width: 100%;
        }
        .tixr-banner__title {
            font-family: 'Montserrat', 'Avenir Next', 'Sharp Sans', 'Nunito Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, 'Noto Sans', sans-serif;
            font-size: 30px;
            font-weight: 800;
            letter-spacing: -0.01em;
            margin: 0;
        }
        </style>
        <div class="tixr-banner">
          <h1 class="tixr-banner__title">TixrOps Agent</h1>
        </div>
        """,
        unsafe_allow_html=True,
    )
    
    # Sidebar
    st.sidebar.title("🔧 Configuration")
    
    # Quick stats
    st.sidebar.markdown("### 📊 Quick Stats")
    st.sidebar.metric("API Status", "🟢 Connected", "Online")
    
    # Main content
    tab1, tab2, tab3, tab4 = st.tabs(["🎯 Dashboard", "🔍 Duplicate Detection", "📈 Pattern Analysis", "🤖 AI Assistant"])
    
    with tab1:
        st.header("📊 Operations Dashboard")
        
        # Display quick stats
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Issues", "156", "12")
        
        with col2:
            st.metric("Critical Issues", "6", "2")
        
        with col3:
            st.metric("Open Issues", "89", "5")
        
        with col4:
            st.metric("Avg Issue Age", "4.2 days", "0.8")
        
        # Mock issues table
        st.subheader("📋 Recent Issues")
        
        mock_issues = [
            {"Key": "TIX-1234", "Summary": "Database timeout error on user login", "Status": "Open", "Priority": "High", "Assignee": "John Doe", "Created": "2024-10-23"},
            {"Key": "TIX-1235", "Summary": "Login authentication fails with 401 error", "Status": "Open", "Priority": "High", "Assignee": "John Doe", "Created": "2024-10-24"},
            {"Key": "TIX-1236", "Summary": "Payment processing fails during checkout", "Status": "Open", "Priority": "Critical", "Assignee": "Alice Johnson", "Created": "2024-10-22"},
            {"Key": "TIX-1237", "Summary": "Connection timeout during checkout process", "Status": "Open", "Priority": "High", "Assignee": "Alice Johnson", "Created": "2024-10-24"},
            {"Key": "TIX-1238", "Summary": "Authentication token expired error", "Status": "Open", "Priority": "Medium", "Assignee": "John Doe", "Created": "2024-10-21"}
        ]
        
        df = pd.DataFrame(mock_issues)
        st.dataframe(df, use_container_width=True)
    
    with tab2:
        st.header("🔍 Duplicate Detection")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Find Duplicate Issues")
            st.write("AI-powered analysis to identify similar Jira issues that might be duplicates.")
            
            if st.button("🔍 Analyze Duplicates"):
                st.success("Found 3 duplicate clusters!")
                
                # Mock duplicate clusters
                clusters = [
                    {
                        "summary": "Database connection timeout issues",
                        "issues": ["TIX-1234", "TIX-1237", "TIX-1239"],
                        "similarity_score": 0.94,
                        "recommendation": "Merge into single issue and assign to Database team"
                    },
                    {
                        "summary": "Authentication and login failures",
                        "issues": ["TIX-1235", "TIX-1238"],
                        "similarity_score": 0.87,
                        "recommendation": "Link as related issues for coordinated fix"
                    },
                    {
                        "summary": "Payment processing failures",
                        "issues": ["TIX-1236", "TIX-1239"],
                        "similarity_score": 0.82,
                        "recommendation": "Consolidate into single payment issue"
                    }
                ]
                
                for i, cluster in enumerate(clusters, 1):
                    with st.expander(f"🎯 Cluster {i}: {cluster['summary']}"):
                        st.write(f"**Similarity Score:** {cluster['similarity_score']:.2f}")
                        st.write(f"**Issues:** {', '.join(cluster['issues'])}")
                        st.write(f"**Recommendation:** {cluster['recommendation']}")
        
        with col2:
            st.subheader("📊 Duplicate Statistics")
            
            st.metric("Duplicate Clusters", "3", "2")
            st.metric("Issues Affected", "8", "5")
            st.metric("Noise Reduction", "23%", "5%")
    
    with tab3:
        st.header("📈 Pattern Analysis")
        
        col1, col2 = st.columns([2, 1])
        
        with col1:
            st.subheader("Recurring Issue Patterns")
            st.write("Identify patterns in issues to understand recurring problems.")
            
            if st.button("📊 Analyze Patterns"):
                st.success("Found 5 recurring patterns!")
                
                # Create pattern chart
                patterns = ["Database Timeouts", "Auth Failures", "Payment Errors", "Email Issues", "API Rate Limiting"]
                frequencies = [23, 15, 12, 8, 6]
                
                fig = px.bar(
                    x=frequencies,
                    y=patterns,
                    orientation='h',
                    title="Top Recurring Issue Patterns",
                    labels={'x': 'Frequency', 'y': 'Pattern'}
                )
                fig.update_layout(height=400)
                st.plotly_chart(fig, use_container_width=True)
                
                # Display pattern details
                pattern_details = [
                    {"name": "Database Timeouts", "frequency": 23, "recommendations": ["Implement connection pooling", "Add database monitoring"]},
                    {"name": "Authentication Failures", "frequency": 15, "recommendations": ["Review token handling", "Implement refresh mechanism"]},
                    {"name": "Payment Gateway Errors", "frequency": 12, "recommendations": ["Add fallback mechanisms", "Implement retry logic"]}
                ]
                
                for pattern in pattern_details:
                    with st.expander(f"🔍 {pattern['name']} ({pattern['frequency']} occurrences)"):
                        st.write("**Recommendations:**")
                        for rec in pattern['recommendations']:
                            st.write(f"• {rec}")
        
        with col2:
            st.subheader("📊 Pattern Statistics")
            
            st.metric("Patterns Found", "5", "2")
            st.metric("Most Common", "Database Timeouts", "23%")
            st.metric("Impact Score", "3.2", "0.5")
    
    with tab4:
        st.header("🤖 AI Assistant")
        
        # Example queries
        st.markdown("### 💡 Example Queries:")
        example_queries = [
            "Show me duplicate Jira tickets from last sprint",
            "Summarize the top recurring outage causes",
            "What are the most common bug patterns this month?",
            "Find similar issues to TIX-1234"
        ]
        
        for query in example_queries:
            if st.button(f"💬 {query}", key=f"example_{query}"):
                st.session_state.user_query = query
        
        # Query input
        user_query = st.text_input(
            "Enter your question:",
            value=st.session_state.get("user_query", ""),
            placeholder="Ask me about duplicates, patterns, or summaries..."
        )
        
        if st.button("🚀 Ask Agent") and user_query:
            with st.spinner("Analyzing your query..."):
                response_data = make_api_request("/api/query", method="POST", data={"query": user_query})
                
                if response_data and response_data.get("success"):
                    st.success("✅ Analysis Complete!")
                    st.markdown("### 🤖 Agent Response:")
                    st.markdown(response_data["response"])
                else:
                    st.error("Failed to process query.")
        
        # Quick actions
        st.subheader("⚡ Quick Actions")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("📊 Full Analysis"):
                st.success("✅ Analysis Complete!")
                st.markdown("### 💡 Key Insights:")
                st.write("• Found 3 duplicate clusters affecting 8 issues")
                st.write("• Most common issue pattern: Database Timeouts (23 occurrences)")
                st.write("• 6 critical issues require immediate attention")
                st.write("• 23% reduction in noise after cleanup recommendations")
        
        with col2:
            if st.button("🔍 Find Duplicates"):
                st.session_state.user_query = "Show me duplicate Jira tickets"
                st.rerun()
        
        with col3:
            if st.button("📈 Pattern Summary"):
                st.session_state.user_query = "Summarize the top recurring patterns"
                st.rerun()

if __name__ == "__main__":
    main()
