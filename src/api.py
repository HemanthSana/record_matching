from fastapi import FastAPI
from src.ingest import DataLoader
from src.preprocess import Preprocessor
from src.candidate_generation import CandidateGenerator
from src.matcher import Matcher

app = FastAPI(
    title="Record Matching API",
    version="1.0"
)

loader = DataLoader(
    "data/crm_events.json",
    "data/calendar_events.json",
    "data/evaluation_labels.json"
)

crm, cal, labels = loader.load()

prep = Preprocessor()

crm = prep.clean_crm(crm)
cal = prep.clean_calendar(cal)

generator = CandidateGenerator()

matcher = Matcher()


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.get("/matches")
def matches():

    candidates = generator.generate(crm, cal)

    predictions = matcher.predict_all(candidates)

    return predictions


@app.get("/best_matches")
def best_matches():

    candidates = generator.generate(crm, cal)

    predictions = matcher.predict_all(candidates)

    predictions = sorted(
        predictions,
        key=lambda x: x["score"],
        reverse=True
    )

    return predictions[:20]