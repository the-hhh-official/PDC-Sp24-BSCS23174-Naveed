from fastapi import FastAPI
from fastapi.responses import JSONResponse
import time

app = FastAPI()

STUDENT_ID = "BSCS23174"

failure_count = 0
circuit_open = False


@app.middleware("http")
async def add_student_id_header(request, call_next):
    response = await call_next(request)
    response.headers["X-Student-ID"] = STUDENT_ID
    return response


def fake_llm_api():
    time.sleep(3)
    raise Exception("LLM API is down")


@app.get("/")
def home():
    return {"message": "StudySync backend is running"}

@app.get("/ask-ai-before")
def ask_ai_before():
    result = fake_llm_api()
    return {"response": result}


@app.get("/ask-ai")
def ask_ai():
    global failure_count, circuit_open

    if circuit_open:
        return JSONResponse(
            content={"response": "AI service is temporarily unavailable. Please try again later."},
            status_code=503
        )

    try:
        result = fake_llm_api()
        failure_count = 0
        return {"response": result}

    except Exception:
        failure_count += 1

        if failure_count >= 3:
            circuit_open = True

        return JSONResponse(
            content={"response": "Fallback response: AI service failed, but app is still working."},
            status_code=503
        )