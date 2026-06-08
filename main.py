from fastapi import FastAPI

# FastAPI অ্যাপ ইনিশিয়ালাইজ করা
app = FastAPI(
    title="NexusRAG API",
    description="Backend API for RAG-based AI Document Assistant using FAISS and Gemini",
    version="1.0.0"
)

# বেসিক রুট (API ঠিকমতো চলছে কিনা চেক করার জন্য)
@app.get("/")
async def root():
    return {
        "status": "success",
        "message": "Welcome to NexusRAG API! The server is running perfectly.",
        "docs": "Go to /docs to see the auto-generated Swagger UI"
    }

# টেস্ট করার জন্য একটি চ্যাট রুট
@app.get("/chat")
async def chat_test(query: str):
    return {
        "user_query": query,
        "bot_response": f"This is a test response for: '{query}'. (AI logic will be integrated here soon!)"
    }
