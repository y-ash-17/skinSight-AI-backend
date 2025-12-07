# from fastapi import FastAPI
# from dotenv import load_dotenv # Import
# load_dotenv()                 # Execute: This loads the .env file in the root directory

# from app import api # Imports the router from your app/api.py file

# # Initialize the main FastAPI app
# app = FastAPI(title="Skin Disease Detection API")

# # Include the router from app/api.py
# # The prefix="/api" means all routes will start with /api (e.g., /api/predict)
# app.include_router(api.router, prefix="/api")

# # A root endpoint just to check if the server is running
# @app.get("/")
# def read_root():
#     return {"message": "Welcome to the Skin Disease Detection API! Go to /docs to test the API."}



from dotenv import load_dotenv
load_dotenv()
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app import api


app = FastAPI(title="Skin Disease Detection API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # later replace with your Vercel URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(api.router, prefix="/api")

@app.get("/")
def read_root():
    return {"message": "Welcome to the Skin Disease Detection API! Go to /docs to test the API."}



