from pathlib import Path
import joblib


class EireeBackend:

    def __init__(self):
        self.base_dir = Path(__file__).resolve().parent
        self.model_dir = self.base_dir / "saved_models"

        self.model = joblib.load(
            self.model_dir / "intent_model.pkl"
        )

        self.vectorizer = joblib.load(
            self.model_dir / "vectorizer.pkl"
        )

    def predict_intent(self, command):

        command = command.strip()
        text = command.lower()

        if text.startswith("open "):
            return {
                "intent": "application_launch",
                "confidence": None
            }

        if text.startswith("search for "):
            return {
                "intent": "web_search",
                "confidence": None
            }

        if text.startswith("set a timer for "):
            return {
                "intent": "timer_set",
                "confidence": None
            }
        if command.lower() in {
            "hi", "hii", "hiii", "hey",
            "heyy", "heyyy", "hello", "helloo"
        }:
            return {
                "intent": "general_greet",
                "confidence": None
            }

        if not command:
            return {
                "intent": "unknown",
                "confidence": None
            }

        features = self.vectorizer.transform([command])

        if features.nnz == 0:
            return {
                "intent": "unknown",
                "confidence": None
            }

        intent = self.model.predict(features)[0]

        confidence = None

        if hasattr(self.model, "predict_proba"):
            probabilities = self.model.predict_proba(features)[0]
            confidence = float(probabilities.max())

        return {
            "intent": str(intent),
            "confidence": confidence
        }


if __name__ == "__main__":

    assistant = EireeBackend()

    print("EIREE AI Assistant - Backend Ready")
    print("Type 'exit' to stop.\n")

    while True:

        command = input("You: ")


        if command.strip().lower() == "exit":
            break

        result = assistant.predict_intent(command)

        print("Intent:", result["intent"])

        if result["confidence"] is not None:
            print(f"Confidence: {result['confidence']:.2%}")
        else:
            print("Confidence: Not available")

        print()