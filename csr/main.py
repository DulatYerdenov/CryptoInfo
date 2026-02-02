from fastapi import FastAPI
from csr.router import router as crypto_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.include_router(crypto_router)   


origins = [
    "http://localhost:5175",
    "http://127.0.0.1:5175", 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
