from abc import ABC, abstractmethod


# 1. Abstract Parent Class (Blueprint)
class MLModel(ABC):
    def __init__(self, name):
        self.name = name

    @abstractmethod
    def train(self, X, y):
        pass

    @abstractmethod
    def predict(self, X):
        pass


# 2. Child Class 1: Linear Regression
class LinearRegression(MLModel):
    def __init__(self):
        super().__init__("Linear Regression")
        self.multiplier = 0.0

    def train(self, X, y):
        # Learn the simple ratio between y and X
        total_x = sum(X)
        if total_x != 0:
            self.multiplier = sum(y) / total_x
        print(f"{self.name} trained. Learned multiplier: {self.multiplier:.2f}")

    def predict(self, X):
        results = []
        for x in X:
            results.append(round(x * self.multiplier, 2))
        return results


# 3. Child Class 2: Decision Tree
class DecisionTree(MLModel):
    def __init__(self):
        super().__init__("Decision Tree")
        self.split_point = 0.0
        self.low_answer = 0.0
        self.high_answer = 0.0

    def train(self, X, y):
        # Split data into two groups: small X and large X
        if len(X) == 0:
            return

        self.split_point = sum(X) / len(X)
        low_values = []
        high_values = []

        for i in range(len(X)):
            if X[i] <= self.split_point:
                low_values.append(y[i])
            else:
                high_values.append(y[i])

        if len(low_values) > 0:
            self.low_answer = sum(low_values) / len(low_values)
            
        if len(high_values) > 0:
            self.high_answer = sum(high_values) / len(high_values)

        print(
            f"{self.name} trained. Rule: <= {self.split_point:.2f} gives {self.low_answer:.2f}, "
            f"above gives {self.high_answer:.2f}"
        )

    def predict(self, X):
        results = []
        for x in X:
            if x <= self.split_point:
                results.append(round(self.low_answer, 2))
            else:
                results.append(round(self.high_answer, 2))
        return results


# 4. Child Class 3: Neural Network
class NeuralNetwork(MLModel):
    def __init__(self):
        super().__init__("Neural Network")
        self.weight = 0.0

    def train(self, X, y):
        # Adjust the weight step by step over 50 rounds
        learning_rate = 0.01
        for _ in range(50):
            for i in range(len(X)):
                guess = X[i] * self.weight
                error = y[i] - guess
                self.weight = self.weight + (error * X[i] * learning_rate)

        print(f"{self.name} trained. Learned weight: {self.weight:.2f}")

    def predict(self, X):
        results = []
        for x in X:
            results.append(round(x * self.weight, 2))
        return results


# 5. Polymorphism Function
def run_model(model):
    # Training data (pattern: y = 2 * x)
    X_train = [1, 2, 3, 4]
    y_train = [2, 4, 6, 8]
    X_test = [1, 5]

    print(f"--- {model.name} ---")
    model.train(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Input: {X_test} -> Predictions: {predictions}\n")


# 6. Main Program
if __name__ == "__main__":
    models = [
        LinearRegression(),
        DecisionTree(),
        NeuralNetwork(),
    ]

    for model in models:
        run_model(model)
