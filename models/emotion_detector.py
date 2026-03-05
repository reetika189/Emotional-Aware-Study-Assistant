from transformers import pipeline
from config import EMOTION_MODEL_NAME

class EmotionDetector:
    def __init__(self):
        self.classifier = pipeline(
            "text-classification",
            model=EMOTION_MODEL_NAME,
            top_k=1
        )

    def detect(self, text):
        result = self.classifier(text)
        emotion = result[0][0]["label"]
        score = result[0][0]["score"]
        return emotion, score