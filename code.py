import numpy as np
import matplotlib.pyplot as plt
fig, axes = plt.subplots(nrows=1, ncols=2, figsize=(10, 4))
def gradient_descent(x,y):
    a=0
    b=0
    cost_history=[]
    itrations=10000
    learning_rate=0.0001
    n=len(x)
    for i in range(itrations):
        y_predicted=b*x+a
        ad=(2/n)*sum(y_predicted-y)
        bd=(2/n)*sum(x*(y_predicted-y))
        a=a-learning_rate*ad
        b=b-learning_rate*bd
        cost=(1/n)*sum((y-y_predicted)**2)
        cost_history.append(cost)
        print(f" a = {a}, b = {b}, itrations = {i}, cost = {cost}")
    return y_predicted,cost_history,itrations
x=np.array([92,56,88,70,80,49,65,35,66,67])
y=np.array([98,68,81,80,83,52,66,30,68,73])
y_predicted,cost_history,itrations=gradient_descent(x,y)
print(y)
print(y_predicted)
axes[0].scatter(x,y,color='r')
axes[0].plot(x,y_predicted)
axes[0].set_title("Scattered  orginal points v/s the line fitting ")
axes[0].set_xlabel("x")
axes[0].set_ylabel("y")
n=[i for i in range(itrations)]
axes[1].plot(n,cost_history)
axes[1].set_title("cost variation along the itrations")
axes[1].set_xlabel("itrations")
axes[1].set_ylabel("cost")
plt.show()
