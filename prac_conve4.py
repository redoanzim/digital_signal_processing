import numpy as np
import matplotlib.pyplot as plt
plx=3
ply=1

def mannual_conv(x,h):
    M=len(x)
    N=len(h)
    output_len=M+N-1
    y=np.zeros(output_len)
    for n in range(output_len):
        for k in range(M):
            if(0<=n-k<N):
                y[n]+=x[k]*h[n-k]
    return y
  
x = np.array([2, 3, -1, 4, -2, 1])
h = np.array([0, 0, 0, 1])
con = mannual_conv(x,h)
x_freq =np.fft.fft(x,len(x)+len(h)-1)
h_freq =np.fft.fft(h,len(x)+len(h)-1)
y_freq = x_freq * h_freq
y_freq_time = np.fft.ifft(y_freq).real



plt.subplot(plx,ply,1)
plt.title('Input Signal')
plt.stem(x,markerfmt='go')

plt.subplot(plx,ply,2)
plt.title("Convolution")
plt.stem(con,markerfmt ='bo')

plt.subplot(plx,ply,3)
plt.title("Frequency Domain ")
plt.stem(y_freq_time,markerfmt='ro')
plt.tight_layout()

plt.show()