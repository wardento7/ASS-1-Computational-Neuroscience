import numpy as np

x1 = 1
x2 = 0

b1 = 0.5
b2 = 0.7

np.random.seed(42)
weights = np.random.uniform(-0.5, 0.5, 8)

w1, w2, w3, w4, w5, w6, w7, w8 = weights

net_h1 = x1*w1 + x2*w2 + b1
net_h2 = x1*w3 + x2*w4 + b1

h1 = np.tanh(net_h1)
h2 = np.tanh(net_h2)

net_o1 = h1*w5 + h2*w6 + b2
net_o2 = h1*w7 + h2*w8 + b2

o1 = np.tanh(net_o1)
o2 = np.tanh(net_o2)

print(o1)
print(o2)