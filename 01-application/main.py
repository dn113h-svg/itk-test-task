import os
import socket
from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    hostname = socket.gethostname()
    return {
        "hostname": hostname,
        "ip": socket.gethostbyname(hostname),
        "author": os.getenv("AUTHOR", "unknown")
    }

@app.get("/health", status_code=200)
def read_root():
    return {"Healthy"}

@app.get("/ready", status_code=200)
def read_root():
    return {"Ready"}