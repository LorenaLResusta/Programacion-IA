"""Red neuronal densa para la demanda de BiciTuria con Keras."""
import os
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "2")
import keras, numpy as np
from demanda import demanda, dividir

VARS = ["hora", "finde", "temp", "lluvia_mm", "lag1", "lag24"]
d = demanda()
d["finde"] = (d.dia >= 5).astype(int)
tr, va, te = dividir(d)
X = {k: p[VARS].to_numpy("float32") for k, p in (("tr", tr), ("va", va), ("te", te))}
y = {k: p.viajes.to_numpy("float32") for k, p in (("tr", tr), ("va", va), ("te", te))}

keras.utils.set_random_seed(1)
norm = keras.layers.Normalization()
norm.adapt(X["tr"])                       # aprende la media y la desviación de cada variable
modelo = keras.Sequential([
    keras.Input(shape=(len(VARS),)),
    norm,
    keras.layers.Dense(64, activation="relu"),
    keras.layers.Dense(32, activation="relu"),
    keras.layers.Dense(1),
])
modelo.compile(optimizer=keras.optimizers.Adam(1e-3), loss="mae")
modelo.summary()
hist = modelo.fit(X["tr"], y["tr"], validation_data=(X["va"], y["va"]),
                  epochs=200, batch_size=64, verbose=0,
                  callbacks=[keras.callbacks.EarlyStopping(patience=15, restore_best_weights=True)])
print("épocas:", len(hist.history["loss"]), "mejor val:", round(min(hist.history["val_loss"]), 2))
print("MAE test:", round(modelo.evaluate(X["te"], y["te"], verbose=0), 2))
g = tr.groupby(["hora", "finde"]).viajes.mean()
print("referencia test:", round(np.mean(np.abs(te.viajes - [g[k] for k in zip(te.hora, te.finde)])), 2))
modelo.save("demanda.keras")
