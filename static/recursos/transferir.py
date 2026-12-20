"""Transferencia de aprendizaje: MobileNetV2 preentrenada con ImageNet, adaptada a 5 clases de flores."""
import os, time
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")
import keras, tensorflow as tf
ruta = keras.utils.get_file("flower_photos",
    "https://storage.googleapis.com/download.tensorflow.org/example_images/flower_photos.tgz", extract=True)
carpeta = os.path.join(ruta, "flower_photos") if os.path.isdir(os.path.join(ruta, "flower_photos")) else ruta
kw = dict(validation_split=0.2, seed=1, image_size=(160, 160), batch_size=32)
tr = keras.utils.image_dataset_from_directory(carpeta, subset="training", **kw)
va = keras.utils.image_dataset_from_directory(carpeta, subset="validation", **kw)
clases = tr.class_names; print(clases)
base = keras.applications.MobileNetV2(input_shape=(160, 160, 3), include_top=False, weights="imagenet", pooling="avg")
base.trainable = False
keras.utils.set_random_seed(1)
ent = keras.Input((160, 160, 3))
x = keras.layers.RandomFlip("horizontal")(ent)
x = keras.applications.mobilenet_v2.preprocess_input(x)
x = base(x, training=False)
x = keras.layers.Dropout(0.2)(x)
sal = keras.layers.Dense(len(clases), activation="softmax")(x)
m = keras.Model(ent, sal)
m.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
print("entrenables", sum(int(tf.size(w)) for w in m.trainable_weights), "total", m.count_params())
t = time.time(); h = m.fit(tr, validation_data=va, epochs=3, verbose=0)
print("congelada", [round(a, 3) for a in h.history["val_accuracy"]], round(time.time() - t))
base.trainable = True
for capa in base.layers[:-20]: capa.trainable = False
m.compile(optimizer=keras.optimizers.Adam(1e-5), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
t = time.time(); h = m.fit(tr, validation_data=va, epochs=2, verbose=0)
print("ajuste fino", [round(a, 3) for a in h.history["val_accuracy"]], round(time.time() - t))
m.save("flores.keras")
