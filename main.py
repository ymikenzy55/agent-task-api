from fastapi import FastAPI

app = FastAPI(title="Agent Task API")

@app.get('/')
def read_root():
    return {"message": "welcome to agent-task-api"}

@app.get('/health')
def check_health():
    return {"status": "ok", "service": "agent-task-api"}