import numpy as np
scores = [[8, 6, 7], [5, 9, 8], [6, 7, 9], [9, 8, 7]]
values = np.array(scores , dtype = float)
print(values.shape , values.size)
print(values[: , 1])

avenger1 = values.mean(axis = 1)
print(avenger1)
avenger2 = values.mean(axis = 0)
print(avenger2)
avenger3 = values[values >= 8]
print(avenger3)

doC = np.array([25, 27, 26, 30, 28, 24, 29] , dtype= float)
minc = doC.min()
maxc = doC.max()
avgc= doC.mean()
dof = doC * 1.8 + 32

print("do c nho nhat" , minc)
print("do c lon nhat" , maxc)
print("do c trun binh" , avgc)
print("do f" , dof)
