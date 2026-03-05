def map_emotion_to_mode(emotion):

    if emotion in ["sadness", "fear"]:
        return "calm"

    elif emotion in ["anger", "disgust"]:
        return "encouraging"

    elif emotion == "neutral":
        return "detailed"

    else:
        return "simple"