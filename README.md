# DSP Fundamentals: Convolution and DFT

A comprehensive Digital Signal Processing project implementing fundamental DSP operations including **convolution** and **Discrete Fourier Transform (DFT)**.

## Project Overview

This project covers two core DSP concepts:
1. **Convolution** - Signal filtering using the input side algorithm
2. **Discrete Fourier Transform (DFT)** - Frequency domain analysis via correlation

## Project Structure

```
DSP_Assignment/
├── README.md                      # Project documentation
├── LICENSE                        # MIT License
├── requirements.txt               # Python dependencies
├── .gitignore                     # Git ignore file
│
├── notebooks/
│   └── DSP_Assignment.ipynb       # Complete Jupyter notebook with implementations
│
├── src/
│   ├── code-template.py           # Student template with TODO tasks
│   └── correct_code_template.py   # Reference solution
│
└── docs/
    └── (Documentation and resources)
```

## Features

### Part 1: Convolution
- **Input Side Algorithm** implementation for discrete convolution
- 3-point moving average filter for noise reduction
- Visual comparison of noisy vs. filtered signals

### Part 2: DFT
- **Direct DFT** computation using correlation method
- Real and imaginary component calculation
- Magnitude spectrum analysis
- Frequency domain visualization of composite signals

## Requirements

- Python 3.7 or higher
- NumPy
- Matplotlib
- Jupyter Notebook

## Installation

1. **Clone the repository:**
```bash
git clone https://github.com/Satheesan-R/DSP_Assignment.git
cd DSP_Assignment
```

2. **Create a virtual environment (recommended):**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## Usage

### Running the Jupyter Notebook
```bash
jupyter notebook DSP_Assignment.ipynb
```

### Using the Code Template
The `code-template.py` file contains placeholder functions with TODO comments. Complete the implementations:

1. **`manual_convolution(x, h)`** - Implement convolution using nested loops
2. **`calculate_dft(x)`** - Implement DFT using sine/cosine basis functions

### Comparing with Solution
Reference the `correct_code_template.py` for the expected implementation.

## Key Parameters

- **Sampling Frequency (FS)**: 1000 Hz
- **Duration**: 1.0 second
- **Number of Samples (N)**: 1000
- **Convolution Kernel**: 3-point moving average [1/3, 1/3, 1/3]
- **Test Signals**:
  - Convolution: 50 Hz sine wave + white noise
  - DFT: 60 Hz + 120 Hz composite signal + noise

## Learning Outcomes

After completing this assignment, you will understand:
- How convolution filters noisy signals
- The mathematics behind FFT (starting with direct DFT)
- Frequency domain analysis and magnitude spectrum
- Practical DSP signal processing techniques

## Notes

- The DFT implementation uses the **input side algorithm** for clarity
- For large datasets, NumPy's optimized `np.fft` is recommended
- All signals are sampled at 1 kHz with proper time vector setup

## Author
Digital Signal Processing Assignment
