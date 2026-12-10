import joblib

from utils.entity_extractor import extract_entities

MODEL_PATH = "models/slu_intent_model.pkl"

# Load trained model
model = joblib.load(MODEL_PATH)


def predict_intent(text):
    text = text.strip()

    if not text:
        return None

    # Step 1: Predict intent
    prediction = model.predict([text])[0]

    # Step 2: Get confidence scores
    probabilities = model.predict_proba([text])[0]
    classes = model.classes_

    results = sorted(
        zip(classes, probabilities),
        key=lambda item: item[1],
        reverse=True
    )[:3]

    confidence = round(
        float(max(probabilities)) * 100, 2
    )

    # Step 3: Extract entities
    entities = extract_entities(text, prediction)

    # Step 4: Return complete SLU result
    return {
        "input": text,
        "intent": prediction,
        "confidence": confidence,
        "entities": entities,
        "top_predictions": [
            {
                "intent": intent,
                "confidence": round(float(score) * 100, 2)
            }
            for intent, score in results
        ]
    }


if __name__ == "__main__":

    test_commands = [
        "Wake me up at 6 AM tomorrow",
        "What's the weather in Chennai?",
        "Play some Tamil songs",
        "Open Chrome",
        "Remind me to call my friend",
        "Search for Python tutorials",
        "What time is it?",
        "Good morning"
    ]

    for command in test_commands:
        result = predict_intent(command)

        print("\n" + "=" * 50)
        print("Input:", result["input"])
        print("Intent:", result["intent"])
        print("Confidence:", f'{result["confidence"]}%')
        print("Entities:", result["entities"])

        print("\nTop 3 predictions:")
        for item in result["top_predictions"]:
            print(
                f'  {item["intent"]}: '
                f'{item["confidence"]}%'
            )
