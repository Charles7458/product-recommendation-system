from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Import your routes
from routes import router as recommender_router

# ==========================================
# CREATE APP
# ==========================================

app = FastAPI(
    title="E-commerce Recommender API",
    description="Provides CF and GRU4Rec recommendations",
    version="1.0.0"
)

# ==========================================
# CORS (IMPORTANT for frontend)
# ==========================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # change this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ==========================================
# INCLUDE ROUTES
# ==========================================

app.include_router(recommender_router)

# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/")
def root():
    return {
        "message": "Recommender API is running 🚀",
        "endpoints": [
            "/recommend/cf/{user_id}",
            "/recommend/gru4rec"
        ]
    }