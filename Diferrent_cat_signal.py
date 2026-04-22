# unit step signal , unit impulse signal, unit ramp signal

# unit impulse signal
import numpy as np
import matplotlib.pyplot as plt
t=[-2,-1,0,1,2]
unit=[]
ramp=[]
impulse=[]

for x in t:
    if(x==0):
        impulse.append(1)
    else:
        impulse.append(0)

for x in t:
    if(x>=0):
        unit.append(1)
    else:
        unit.append(0)

for x in t:
    if(x>=0):
        ramp.append(x)
    else:
        ramp.append(0)
    

plt.subplot(311)
plt.stem(t,impulse,markerfmt='ro')


plt.subplot(312)
plt.stem(t,unit,markerfmt='go')

plt.subplot(313)
plt.stem(t,ramp,markerfmt='bo')
plt.show()
