import numpy as np

data=np.genfromtxt('data.csv',delimiter=',',dtype=str,skip_header=0)
print("Loaded Data :")
print(data) 