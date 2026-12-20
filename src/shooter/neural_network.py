import numpy as np


class Layer:
    def __init__(self, AmountOfInputs, AmountOfNeurons) -> None:
        self.weights = 0.1 * np.random.rand(AmountOfInputs, AmountOfNeurons)
        self.biases = np.zeros((1, AmountOfNeurons))
        self.Output = None

    def Forward(self, inputs):
        self.Output = np.dot(inputs, self.weights) + self.biases

    def Mutated(self, strength=0.03):
        child = Layer(*self.weights.shape)
        child.weights = self.weights + strength * np.random.randn(*self.weights.shape)
        child.biases = self.biases + strength * np.random.randn(*self.biases.shape)
        return child


class ActivationReLU:
    def Forward(self, inputs):
        self.Output = np.maximum(0, inputs)


class NeuralNetwork:
    def __init__(self) -> None:
        self.Layer1 = Layer(100, 128)
        self.Layer2 = Layer(128, 64)
        self.Layer3 = Layer(64, 32)
        self.Activation1 = ActivationReLU()
        self.Activation2 = ActivationReLU()
