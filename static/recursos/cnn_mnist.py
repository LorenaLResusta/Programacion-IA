"""CNN pequeña para reconocer dígitos escritos a mano (MNIST) con retrollamadas y TensorBoard."""
import os
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
import keras, numpy as np
(xtr, ytr), (xte, yte) = keras.datasets.mnist.load_data()
xtr = xtr[..., None].astype("float32") / 255; xte = xte[..., None].astype("float32") / 255
keras.utils.set_random_seed(1)
m = keras.Sequential([
    keras.Input(shape=(28, 28, 1)),
    keras.layers.Conv2D(16, 3, activation="relu"),
    keras.layers.MaxPooling2D(),
    keras.layers.Conv2D(32, 3, activation="relu"),
    keras.layers.MaxPooling2D(),
    keras.layers.Flatten(),
    keras.layers.Dropout(0.3),
    keras.layers.Dense(10, activation="softmax"),
])
m.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
print(m.count_params())
cb = [keras.callbacks.EarlyStopping(monitor="val_accuracy", patience=2, restore_best_weights=True),
      keras.callbacks.ModelCheckpoint("mejor.keras", monitor="val_accuracy", save_best_only=True),
      keras.callbacks.TensorBoard("registros/cnn")]
import time; t=time.time()
h = m.fit(xtr, ytr, validation_split=0.1, epochs=5, batch_size=128, verbose=0, callbacks=cb)
print([round(a,4) for a in h.history["val_accuracy"]], round(time.time()-t))
print("test", m.evaluate(xte, yte, verbose=0))
