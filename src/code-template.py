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

# 2. Composite Signal for DFT (60Hz and 120Hz)
x_dft = np.sin(2 * np.pi * 60 * t) + 0.5 * np.sin(2 * np.pi * 120 * t)

# --- STUDENT TO IMPLEMENT ---

def manual_convolution(x, h):
    """
    Implements the Input Side Algorithm.
    x: input signal
    h: impulse response
    """
    # TODO: Initialize output array y with zeros
    # TODO: Use nested loops to implement the input side algorithm
    pass

def calculate_dft(x):
    """
    Implements the DFT via correlation.
    Returns: Magnitude Spectrum
    """
    # TODO: Implement ReX and ImX using cosine and sine basis functions
    # TODO: Calculate Magnitude from ReX and ImX
    pass

# --- VISUALIZATION WRAPPER ---

def plot_results():
    # Placeholder for Moving Average Filter kernel
    h = np.ones(3) / 3 
    
    # Convolution Plot
    plt.figure(figsize=(12, 5))
    plt.subplot(2, 1, 1)
    plt.plot(t[:100], x_conv[:100], label="Noisy Input")
    # y_filtered = manual_convolution(x_conv, h) 
    # plt.plot(t[:100], y_filtered[:100], label="Filtered Output", linewidth=2)
    plt.title("Part 1: Convolution (Time Domain)")
    plt.legend()
    
    # DFT Plot
    plt.subplot(2, 1, 2)
    # mag_spectrum = calculate_dft(x_dft)
    # freq_axis = np.arange(len(mag_spectrum)) * (FS / N)
    # plt.stem(freq_axis[:150], mag_spectrum[:150]) 
    plt.title("Part 2: DFT Magnitude Spectrum (Frequency Domain)")
    plt.xlabel("Frequency (Hz)")
    
    plt.tight_layout()
    plt.show()

if __name__ == "__main__":
    plot_results()
