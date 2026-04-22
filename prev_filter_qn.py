import numpy as np
import matplotlib.pyplot as plt
from scipy import signal

# --- Parameters ---
fs = 1000  # Sampling frequency
t = np.linspace(0, 0.5, fs, endpoint=False)  # 0.5 seconds of data

# 1. Create noisy signal (10 Hz signal + 100 Hz noise)
clean_signal = np.sin(2 * np.pi * 10 * t)
noise = 0.5 * np.sin(2 * np.pi * 100 * t)
noisy_signal = clean_signal + noise

# 2. Design Low-Pass FIR Filter (Cutoff = 20 Hz)
# N=51 is a typical choice for a smooth responseJ
N = 51 
cutoff_hz = 20
# firwin uses the window method (Hamming is the default)
h = signal.firwin(N, cutoff_hz, fs=fs, window='hamming')

# 3. Filter the signal using Convolution
# 'same' ensures the output is the same length as the input
filtered_signal = np.convolve(noisy_signal, h, mode='same')

# --- Plotting ---
plt.figure(figsize=(12, 8))

# Plot Noisy Signal
plt.subplot(2, 1, 1)
plt.plot(t, noisy_signal, color='red', alpha=0.7, label='Noisy (10Hz + 100Hz)')
plt.title('Original Noisy Signal')
plt.grid(True)
plt.legend()

# Plot Filtered Signal
plt.subplot(2, 1, 2)
plt.plot(t, filtered_signal, color='blue', linewidth=2, label='Filtered (20Hz LPF)')
plt.plot(t, clean_signal, 'k--', alpha=0.5, label='Original Clean Signal')
plt.title('Filtered Signal using Convolution')
plt.xlabel('Time (s)')
plt.grid(True)
plt.legend()

plt.tight_layout()
plt.show()