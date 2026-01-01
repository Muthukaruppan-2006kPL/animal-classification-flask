import numpy as np
from model.mobilenet_model import model, preprocess


LABEL_MAP = {
"dog": "dog", "cat": "cat", "horse": "horse", "cow": "cow",
"elephant": "elephant", "lion": "lion", "tiger": "tiger",
"bear": "bear", "deer": "deer", "monkey": "monkey",
"zebra": "zebra", "giraffe": "giraffe", "sheep": "sheep",
"goat": "goat", "rabbit": "rabbit", "fox": "fox",
"wolf": "wolf", "kangaroo": "kangaroo", "panda": "panda",
"camel": "camel"
}


def predict_animal(image_path):
    preds = model.predict(preprocess(image_path))
    label = np.argmax(preds)
    return list(LABEL_MAP.values())[label % 20]