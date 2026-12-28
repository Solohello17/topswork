"""Load and prepare the Fashion MNIST dataset."""

import tensorflow as tf

CLASS_NAMES = [
    "T-shirt/top", "Trouser", "Pullover", "Dress", "Coat",
    "Sandal", "Shirt", "Sneaker", "Bag", "Ankle boot",
]


def load_data():
    """Return train, validation and test sets with pixels in [0, 1]."""
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.fashion_mnist.load_data()

    # Scale pixel values from 0-255 to 0-1
    x_train = x_train.astype("float32") / 255.0
    x_test = x_test.astype("float32") / 255.0

    # Add the channel dimension: (28, 28) becomes (28, 28, 1)
    x_train = x_train[..., None]
    x_test = x_test[..., None]

    # Keep the last 10,000 training images for validation
    x_val, y_val = x_train[-10000:], y_train[-10000:]
    x_train, y_train = x_train[:-10000], y_train[:-10000]

    return (x_train, y_train), (x_val, y_val), (x_test, y_test)
