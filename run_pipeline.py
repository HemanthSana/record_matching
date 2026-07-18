print('Pipeline placeholder')
from src.ingest import DataLoader
from src.preprocess import Preprocessor
from src.candidate_generation import CandidateGenerator
from src.matcher import Matcher
from src.evaluator import Evaluator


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

candidates = generator.generate(crm, cal)

matcher = Matcher()

predictions = matcher.predict_all(candidates)

evaluator = Evaluator()

results = evaluator.evaluate(predictions, labels)

print("\n========== RESULTS ==========")
print(f"Precision : {results['precision']}")
print(f"Recall    : {results['recall']}")
print(f"F1 Score  : {results['f1']}")
print("Confusion Matrix")
print(results["confusion_matrix"])