# Record Matching System

## Overview

This project matches CRM meeting records with Calendar events using a weighted similarity model.

## Approach

1. Data ingestion
2. Data cleaning
3. Candidate generation (blocking)
4. Feature engineering
5. Weighted similarity scoring
6. Evaluation
7. REST API

## Features Used

- Title similarity
- Client/company similarity
- Attendee overlap
- Owner-organizer similarity
- Time similarity
- Location similarity

## Evaluation

Metrics:

- Precision
- Recall
- F1 Score
- Confusion Matrix

## Running

pip install -r requirements.txt

python run_pipeline.py

uvicorn src.api:app --reload

## API

GET /health

GET /matches

GET /best_matches

## Future Improvements

- Sentence Transformer embeddings
- Learned weights (XGBoost/LightGBM)
- Active learning
- Approximate nearest-neighbor search
- Better timezone normalization

## AI Usage

Used ChatGPT to:

- Scaffold the project
- Generate boilerplate
- Review architecture

All generated code was reviewed and adapted to the provided dataset.

record-matching/
├── data/
├── src/
│ ├── **init**.py
│ ├── ingest.py
│ ├── preprocess.py
│ ├── utils.py
│ ├── candidate_generation.py
│ ├── features.py
│ ├── matcher.py
│ ├── evaluator.py
│ └── api.py
├── tests/
│ └── test_matcher.py
├── requirements.txt
├── run_pipeline.py
├── Dockerfile
├── README.md
└── .gitignore
