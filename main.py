from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Language Engine")

class Answer(BaseModel):
    words: list[str]

@app.get("/health")
def health():
    return {"status": "ok"}

@app.get("/exercise")
def exercise():
    return {"prompt": "나는 피자를 좋아한다", "words": ["pizza", "I", "like"]}

@app.post("/exercise/check")
def check(answer: Answer):
    return {"correct": answer.words == ["I", "like", "pizza"]}
