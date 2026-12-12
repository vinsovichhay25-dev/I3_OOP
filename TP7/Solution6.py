class MLModel:
    def __init__(self, model_name, learning_rate):
        self.model_name = model_name
        self.learning_rate = learning_rate

    def train(self):
        raise NotImplementedError("Each model must define how it trains.")

    def predict(self, data):
        raise NotImplementedError("Each model must define how it predicts.")


class LinearRegression(MLModel):
    def train(self):
        return "Training Linear Regression..."

    def predict(self, data):
        return 2 * data + 5.5


class DecisionTree(MLModel):
    def train(self):
        return "Training Decision Tree..."

    def predict(self, data):
        if data >= 50:
            return "Class A"
        return "Class B"


class NeuralNetwork(MLModel):
    def __init__(self, model_name, learning_rate, epochs):
        super().__init__(model_name, learning_rate)
        self.epochs = epochs

    def train(self):
        return "Training Neural Network..."

    def predict(self, data):
        # One neuron with a fixed weight, a bias and a ReLU activation.
        return max(0, 0.01 * data + 0.35)


if __name__ == "__main__":
    models = [
        LinearRegression("Linear Regression", 0.01),
        DecisionTree("Decision Tree", 0.1),
        NeuralNetwork("Neural Network", 0.001, 100),
    ]

    print("========== MACHINE LEARNING MODELS ==========")
    for model in models:
        print(f"\nModel: {model.model_name}")
        if isinstance(model, NeuralNetwork):
            print(f"Epochs: {model.epochs}")
        print(model.train())
        print(f"Prediction: {model.predict(60)}")
