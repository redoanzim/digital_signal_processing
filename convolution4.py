#convolution in time domain equal to multiplication in frequency domain
import numpy as np
import matplotlib.pyplot as plt


def manual_convolution(x, h):
    N, M = len(x), len(h)
    output_len = N + M - 1
    y = np.zeros(output_len)
    for n in range(output_len):
        for k in range(N):
            if 0 <= n - k < M:
                y[n] += x[k] * h[n - k]
    return y

# 1. Define Signal and Impulse del(n-3)
x = np.array([2, 3, -1, 4, -2, 1])
h = np.array([0, 0, 0, 1]) # Shift of 3

# 2. Time Domain: Manual Method
y_manual = manual_convolution(x, h)

# 3. Time Domain: Built-in NumPy Method
y_numpy = np.convolve(x, h)

# 4. Frequency Domain: Multiplication Property
# Length must be N + M - 1 to avoid circular aliasing
n_fft = len(x) + len(h) - 1
X_freq = np.fft.fft(x, n_fft)
H_freq = np.fft.fft(h, n_fft)
Y_freq = X_freq * H_freq
y_fft_method = np.fft.ifft(Y_freq).real

# --- Visualizing the Results ---
plt.figure(figsize=(12, 10))

# Input Signal
plt.subplot(4, 1, 1)
plt.stem(x, linefmt='g-', markerfmt='go', basefmt='k')
plt.title("1. Input Signal $x[n]$")
plt.grid(True, alpha=0.3)

# Manual Convolution Result
plt.subplot(4, 1, 2)
plt.stem(y_manual, linefmt='b-', markerfmt='bo', basefmt='k')
plt.title("2. Manual Time-Domain Convolution (Shifted $x[n-3]$)")
plt.grid(True, alpha=0.3)

# NumPy Convolution Result
plt.subplot(4, 1, 3)
plt.stem(y_numpy, linefmt='m-', markerfmt='mo', basefmt='k')
plt.title("3. NumPy Built-in `np.convolve` Result")
plt.grid(True, alpha=0.3)

# FFT Multiplication Result
plt.subplot(4, 1, 4)
plt.stem(y_fft_method, linefmt='r-', markerfmt='ro', basefmt='k')
plt.title("4. Frequency Domain Multiplication Result (IFFT of $X \cdot H$)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()

# Verification Print
print(f"Manual Result: {y_manual}")
print(f"FFT Result:    {y_fft_method.round(1)}")