import numpy as np
import matplotlib.pyplot as plt

# 1. Generate a sine wave
fs = 1000  # Sampling frequency
f = 5      # Frequency of sine wave (5 Hz)
t = np.linspace(0, 1, fs)  # 1 second duration
original_signal = np.sin(2 * np.pi * f * t)

# 2. Create a delayed version (delay by 10 samples)
delay_samples = 10
# Shift the signal and pad with zeros
zero_padding=np.zeros(delay_samples)
del_signal= original_signal[:-delay_samples]
delayed_signal = np.concatenate((zero_padding,del_signal))


# 3. Compute the cross-correlation
# 'full' mode returns a correlation of size (N + M - 1)
correlation = np.correlate(original_signal, delayed_signal, mode='full')
lags = np.arange(-len(original_signal) + 1, len(original_signal))

# 4. Identify the delay using the peak position
peak_index = np.argmax(correlation)
estimated_delay = lags[peak_index]

print(f"True Delay: {delay_samples} samples")
print(f"Estimated Delay from Peak: {estimated_delay} samples")

# Plotting the results
plt.figure(figsize=(12, 8))

# Subplot 1: Signals
plt.subplot(2, 1, 1)
plt.stem(t[:100], original_signal[:100],
         label='Original Signal', linefmt='g-', markerfmt='go')
plt.stem(t[:100], delayed_signal[:100],
         label=f'Delayed Signal (Delay = {delay_samples} samples)', linefmt='r-', markerfmt='ro')
plt.title('Original vs Delayed Sine Wave (First 100 Samples)')
plt.xlabel('Time [s]')
plt.ylabel('Amplitude')
plt.legend()
plt.grid(True)

# Subplot 2: Cross-Correlation
plt.subplot(2, 1, 2)
plt.plot(lags, correlation, color='red')
plt.axvline(x=estimated_delay, color='black', linestyle=':',
            label=f'Peak at Lag {estimated_delay}')
plt.title('Cross-Correlation of Original and Delayed Signal')
plt.xlabel('Lag [Samples]')
plt.ylabel('Correlation Coefficient')
plt.legend()
plt.grid(True)

plt.tight_layout()
plt.show()
