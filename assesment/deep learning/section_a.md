# Section A: Concept Application

**1. Why is Deep Learning more suitable than traditional ML for raw image data?**

Traditional ML usually needs features that are designed by hand, such as edges or shapes. A 28x28
image has 784 raw pixel values, and one pixel alone says very little. Deep Learning learns the useful
features by itself, layer by layer, from edges to shapes to whole objects.

**2. Stages of the Deep Learning workflow**

1. Define the problem
2. Collect the data
3. Preprocess the data (clean, normalize, reshape, split)
4. Design the model architecture
5. Compile the model (loss function, optimizer, metrics)
6. Train the model
7. Evaluate the model
8. Tune and improve
9. Deploy and monitor

**3. What is the artificial equivalent of the neuron's threshold?**

The **activation function**, together with the **bias**. The neuron adds up the weighted inputs and the
bias, and the activation function decides what is passed on. For example, ReLU gives 0 when the sum is
below 0 and passes the value when it is above 0.

**4. What property of CNNs makes them better for images than a plain ANN?**

A CNN keeps the **spatial structure** of the image. Its filters look at small neighbouring areas (local
connectivity) and the same filter is used over the whole image (weight sharing). So a pattern can be
detected wherever it appears. A plain ANN flattens the image and loses this arrangement.

**5. Two factors that enabled modern Deep Learning**

- Large labelled datasets, mainly because of the internet.
- Faster hardware, especially GPUs.
