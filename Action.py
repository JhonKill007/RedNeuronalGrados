import tensorflow as tf
import numpy as np

modelo = tf.keras.models.load_model("modelo_celsius_fahrenheit.keras")

print("Hagamos una prediccion!")
resultado = modelo.predict(np.array([32.0]))
print(f"32°C son {resultado[0][0]:.2f}°F")