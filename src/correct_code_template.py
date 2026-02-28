import numpy as np
import matplotlib.pyplot as plt
import time

# --- CONSTANTS ---
FS = 1000 # Sampling Frequency (Hz)
DURATION = 1.0 # Duration in seconds
N = int(FS * DURATION) # Number of samples
t = np.linspace(0, DURATION, N, endpoint=False)

# --- SIGNAL GENERATION ---
# 1. Sine wave + White Noise for Convolution
clean_signal = np.sin(2 * np.pi * 50 * t)
noise = 0.5 * np.random.normal(size=N)
x_conv = clean_signal + noise

# 2. Composite Signal for DFT (60Hz and 120Hz) + noise
x_dft = np.sin(2 * np.pi * 60 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)
x_dft += 0.2 * np.random.normal(size=N) 
# --- STUDENT TO IMPLEMENT ---

def manual_convolution(x, h):
    """
    Implements the Input Side Algorithm.
    x: input signal (length N)
    h: impulse response (length M)
    """
    N = len(x)
    M = len(h)
    y = np.zeros(N)  
    
    for n in range(N):  
        for m in range(M):
            if n - m >= 0:  
                y[n] += x[n - m] * h[m]
    
    return y

def calculate_dft(x):
    """
    Implements the DFT via correlation.
    Returns: Magnitude Spectrum
    """
    N = len(x)
    ReX = np.zeros(N)
    ImX = np.zeros(N)
    
    # DFT equations
    for k in range(N):
        for n in range(N):
            angle = 2 * np.pi * k * n / N
            ReX[k] += x[n] * np.cos(angle)
            ImX[k] += -x[n] * np.sin(angle)  
    
    # Magnitude spectrum
    MagX = np.sqrt(ReX**2 + ImX**2)
    return MagX


def plot_results():
    # 3-point Moving Average Filter kernel
    h = np.ones(3) / 3 
    
    # Convolution Plot
    plt.figure(figsize=(12, 8))
    
    plt.subplot(2, 2, 1)
    y_filtered = manual_convolution(x_conv, h)
    plt.plot(t[:200], x_conv[:200], 'b-', label="Noisy Input", alpha=0.7)
    plt.plot(t[:200], y_filtered[:200], 'r-', label="Filtered Output", linewidth=2)
    plt.title("Part 1: Convolution (Time Domain)")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    plt.legend()
    
    # Convolution Difference
    plt.subplot(2, 2, 2)
    plt.plot(t[:200], y_filtered[:200] - x_conv[:200], 'g-', linewidth=1)
    plt.title("Noise Removed (Filtered - Original)")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude Difference")
    plt.grid(True)
    
    # DFT Plot
    plt.subplot(2, 2, 3)
    mag_spectrum = calculate_dft(x_dft)
    freq_axis = np.arange(len(mag_spectrum)) * (FS / N)
    plt.plot(freq_axis[:200], mag_spectrum[:200], 'm-', linewidth=1)
    plt.title("Part 2: DFT Magnitude Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Magnitude")
    plt.grid(True)
    plt.xlim(0, 200)
    
    # Time domain DFT input
    plt.subplot(2, 2, 4)
    plt.plot(t[:200], x_dft[:200])
    plt.title("DFT Input Signal (60Hz + 120Hz + Noise)")
    plt.xlabel("Time (s)")
    plt.ylabel("Amplitude")
    plt.grid(True)
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_results()
