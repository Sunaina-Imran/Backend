from fastapi import FastAPI
from routes.post_routes import router as post_router

from database import Base, engine

from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)
app = FastAPI(title="LinkedIn Post Generator API")

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this to specific origins in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include the routes from post_routes.py
app.include_router(post_router, prefix="/api", tags=["posts"])

@app.get("/")
def read_root():
    return {"message": "LinkedIn Post Generator Pro API is running"}