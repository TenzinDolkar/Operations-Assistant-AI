from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
from pydantic import BaseModel
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="TixrOps Agent API",
    description="AI-driven operations tool for analyzing Jira issues",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    query: str
    max_results: Optional[int] = 100

@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "TixrOps Agent API",
        "version": "1.0.0",
        "description": "AI-driven operations tool for analyzing Jira issues",
        "endpoints": {
            "issues": "/api/issues",
            "duplicates": "/api/duplicates",
            "patterns": "/api/patterns",
            "analyze": "/api/analyze",
            "docs": "/docs"
        }
    }

@app.post("/api/query")
async def query_agent(request: QueryRequest):
    """Natural language query interface for the agent"""
    try:
        query = request.query.lower()
        
        # Simple query routing with mock responses
        if "duplicate" in query or "similar" in query:
            response = """Found 3 duplicate clusters:

**Cluster 1**: Database connection timeout issues
Issues: TIX-1234, TIX-1237, TIX-1239
Recommendation: Merge into single issue and assign to Database team

**Cluster 2**: Authentication and login failures
Issues: TIX-1235, TIX-1238
Recommendation: Link as related issues for coordinated fix

**Cluster 3**: Payment processing failures
Issues: TIX-1236, TIX-1239
Recommendation: Consolidate into single payment issue"""
            
            return {"success": True, "response": response}
        
        elif "pattern" in query or "recurring" in query:
            response = """Found 5 recurring patterns:

**1. Database Timeouts**: 23 occurrences
Recommendations: Implement connection pooling, Add database monitoring

**2. Authentication Failures**: 15 occurrences
Recommendations: Review token handling, Implement refresh mechanism

**3. Payment Gateway Errors**: 12 occurrences
Recommendations: Add fallback mechanisms, Implement retry logic

**4. Email Delivery Issues**: 8 occurrences
Recommendations: Review email service, Add delivery monitoring

**5. API Rate Limiting**: 6 occurrences
Recommendations: Implement rate limiting, Add API monitoring"""
            
            return {"success": True, "response": response}
        
        elif "summary" in query or "overview" in query:
            response = """**TixrOps Analysis Summary**

Total Issues Analyzed: 156
Duplicate Clusters: 3
Recurring Patterns: 5

**Key Insights:**
• Found 3 duplicate clusters affecting 8 issues
• Most common issue pattern: Database Timeouts (23 occurrences)
• 6 critical issues require immediate attention
• 23% reduction in noise after cleanup recommendations"""
            
            return {"success": True, "response": response}
        
        else:
            return {
                "success": True, 
                "response": "I can help you analyze duplicates, patterns, or provide summaries. Try asking about 'duplicate issues', 'recurring patterns', or 'summary'."
            }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
