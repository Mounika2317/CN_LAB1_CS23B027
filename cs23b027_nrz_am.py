import numpy as np
import matplotlib.pyplot as plt

# -----------------------------
# Parameters
# -----------------------------
data = [1, 0, 1, 0, 1, 1, 0]
samples_per_bit = 200
bit_duration = 1
fc = 20  # carrier frequency (Hz)

# -----------------------------
# NRZ Encoding (+1 for 1, -1 for 0)
# -----------------------------
nrz_signal = []
for bit in data:
    if bit == 1:
        nrz_signal.extend([1] * samples_per_bit)
    else:
        nrz_signal.extend([-1] * samples_per_bit)

nrz_signal = np.array(nrz_signal)
t = np.linspace(0, len(data) * bit_duration, len(nrz_signal), endpoint=False)

# -----------------------------
# Carrier Signal
# -----------------------------
carrier = np.sin(2 * np.pi * fc * t)

# -----------------------------
# Amplitude Modulation
# -----------------------------
am_signal = nrz_signal * carrier

# -----------------------------
# Plotting
# -----------------------------
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.plot(t, nrz_signal)
plt.title("NRZ Message Signal")
plt.grid(True)

plt.subplot(3, 1, 2)
plt.plot(t, carrier)
plt.title("Carrier Signal (fc = 20 Hz)")
plt.grid(True)

plt.subplot(3, 1, 3)
plt.plot(t, am_signal)
plt.title("AM Modulated Signal")
plt.grid(True)

plt.tight_layout()
plt.savefig("amplots.pdf")
# plt.show() removed for headless system

