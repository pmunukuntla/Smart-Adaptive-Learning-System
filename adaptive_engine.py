# adaptive_engine.py

import numpy as np
from sklearn.tree import DecisionTreeClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


class AdaptiveLearningEngine:

    def __init__(self):

        # Generate sample training data
        np.random.seed(42)

        records = []

        for _ in range(1000):

            accuracy = np.random.randint(0, 101)
            hints = np.random.randint(0, 6)
            response_time = np.random.randint(5, 61)

            # Calculate student performance score
            score = (
                accuracy
                - (hints * 5)
                - max(0, response_time - 20) * 0.3
            )

            if score < 45:
                level = "Beginner"

            elif score < 75:
                level = "Intermediate"

            else:
                level = "Advanced"

            records.append([
                accuracy,
                hints,
                response_time,
                level
            ])

        data = np.array(records, dtype=object)

        X = data[:, :3].astype(float)
        y = data[:, 3]

        # Create machine learning model
        self.model = Pipeline([
            ("scaler", StandardScaler()),
            ("classifier", DecisionTreeClassifier(
                max_depth=5,
                random_state=42
            ))
        ])

        self.model.fit(X, y)

    def predict_learning_level(
        self,
        accuracy,
        hints,
        response_time
    ):

        student_data = [[
            accuracy,
            hints,
            response_time
        ]]

        prediction = self.model.predict(student_data)

        return prediction[0]