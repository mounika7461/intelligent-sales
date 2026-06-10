import joblib

def load_model():

    model = joblib.load(
        "data/models/random_forest.pkl"
    )

    return model