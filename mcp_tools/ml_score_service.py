# mcp_tools/ml_score_service.py
from fastapi import FastAPI
from pydantic import BaseModel
import joblib, numpy as np, os

app = FastAPI(title="ML Score Service")
MODEL_PATH = os.path.join('..','models','rf_model.joblib')  # we will save model here after training
clf = None

class ScoreReq(BaseModel):
    features: list

@app.on_event("startup")
def load_model():
    global clf
    if os.path.exists(MODEL_PATH):
        clf = joblib.load(MODEL_PATH)

@app.post("/score")
def score(req: ScoreReq):
    global clf
    arr = np.array(req.features).reshape(1, -1)
    if clf is None:
        return {"prediction": None, "probability": None, "error": "model not loaded"}
    pred = int(clf.predict(arr)[0])
    prob = float(clf.predict_proba(arr)[0,1])
    return {"prediction": pred, "probability": prob}
