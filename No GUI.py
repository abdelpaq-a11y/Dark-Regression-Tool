import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
data = [(-1,0), (0,2), (1,4), (2,5), (4,7), (11,13), (12,16), (3,5.5), (20,25)]
df = pd.DataFrame(data, columns=['x','y'])
x = df['x']
y = df['y']
# 1-Represent the above data in Scatter plot.
plt.figure()
plt.scatter(x, y)
plt.xlabel("x")
plt.ylabel("y")
plt.title("Scatter Plot")
plt.show()
# 2-Find the least square regression line.
slope, intercept = np.polyfit(x, y, 1)
print("Slope (m) =", slope)
print("Intercept (b) =", intercept)
#3-Find the correlation coefficient.
correlation = df.corr().iloc[0,1]
print("Correlation Coefficient (r) =", correlation)
#4-predict y when x=21.
x_new = 21
y_pred = slope * x_new + intercept
print("Predicted y when x=21 =", y_pred)
