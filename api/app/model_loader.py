import joblib

MODEL_PATH = "models/pipeline_final.joblib"


def load_model():
    return joblib.load(MODEL_PATH)