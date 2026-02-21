import numpy as np

def tanh(z):
    return np.tanh(z)
inputs = np.array([0.05, 0.10])
weights = np.random.uniform(-0.5, 0.5, 2)
b1, b2 = 0.5, 0.7
net_input = np.dot(inputs, weights) + b1
output = tanh(net_input)
print(f"Random Weights: {weights}")
print(f"Network Output: {output}")