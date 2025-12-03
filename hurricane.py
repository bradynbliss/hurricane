#hurricane rafael project
import numpy as np
import seaborn as sns #this goes at the top of the file
import matplotlib.pyplot as plt
from fitting_functions import *
from scipy.stats import norm
import scipy
data = np.loadtxt('Rafael.csv',delimiter=',',dtype=str)
strmB = data[1:,1]
mB = [float(i) for i in strmB]
print(mB)
strknots = data[1:,2]
knots = [float(i) for i in strknots]
print(knots)
assert mB_to_Pa(5) == 500

assert round(kt_to_metric(150) ) == 77

pascalpressures = [mB_to_Pa(i) for i in mB]
velocities = [round(kt_to_metric(j)) for j in knots]
print(pascalpressures)
print(velocities)

times = np.linspace(0,len(velocities)*6-6,int((len(velocities)*6-6)/6)+ 1)
print(times)
storm_cats = data[1:,3]
sns.scatterplot(x=times, y=pascalpressures) #this goes after you did all the list comprehension
ax = sns.scatterplot(x=times, y=pascalpressures, hue = storm_cats) 
ax.set(xlabel="Time (hrs)", ylabel="Pressure(Pa)")
plt.show()

storm_cats = data[1:,3]
sns.scatterplot(x=times, y=velocities) #this goes after you did all the list comprehension
ax = sns.scatterplot(x=times, y=velocities, hue = storm_cats) 
ax.set(xlabel="Time (hrs)", ylabel="Windspeed(m/s)")
plt.show()

storm_cats = data[1:,3]
x_data = pascalpressures
y_data = velocities
params, params_cov = scipy.optimize.curve_fit(linear, x_data, y_data)
slope = params[0]
intercept = params[1]
print('y ={:.2f} * x +({:.2f})'.format(slope,intercept))
plt.figure()
plt.scatter(x_data, y_data, label='Data')
print(x_data)
print(slope)
linear(x_data,5,intercept)

plt.plot(x_data,linear(slope,x_data,intercept),label='Fitted line')
plt.legend(loc='best')
plt.xlabel("pressure(Pa)")
plt.ylabel("velocity (m/s)")
plt.show()
print_equation(slope,intercept,"Pascals","m/s")


