import csv
import tensorflow as tf
import numpy as np
from sklearn.model_selection import train_test_split

# Read data
with open("banknotes.csv") as f:
    reader = csv.reader(f)
    next(reader)

    data = []
    for row in reader:
        data.append({
            "evidence": [float(cell) for cell in row[:4]],
            "label": 1 if row[4] == "0" else 0
        })

# Convert to NumPy arrays
evidence = np.array([row["evidence"] for row in data], dtype="float32")
labels = np.array([row["label"] for row in data], dtype="float32")

X_training, X_testing, y_training, y_testing = train_test_split(
    evidence, labels, test_size=0.4
)

# Model as before
model = tf.keras.models.Sequential([
    tf.keras.Input(shape=(4,)),                 # <-- instead of input_shape in Dense
    tf.keras.layers.Dense(8, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])

model.compile(
    optimizer="adam",
    loss="binary_crossentropy",
    metrics=["accuracy"]
)
model.fit(X_training, y_training, epochs=20)
model.evaluate(X_testing, y_testing, verbose=2)
