import numpy as np

def major_chord(f, Fs):
    t = np.arange(0, 0.5, 1/Fs)
    f_root = f
    f_third = f * 2**(4/12)
    f_fifth = f * 2**(7/12)
    x = (np.sin(2*np.pi*f_root*t) +
         np.sin(2*np.pi*f_third*t) +
         np.sin(2*np.pi*f_fifth*t))
    return x

def dft_matrix(N):
    k = np.arange(N).reshape((N, 1))
    n = np.arange(N).reshape((1, N))
    W = np.exp(-1j * 2 * np.pi * k * n / N)
    return W

def spectral_analysis(x, Fs):
    N = len(x)
    W = dft_matrix(N)
    X = W @ x
    mag = np.abs(X[:N//2])
    top3 = np.argsort(mag)[-3:]
    freqs = top3 * Fs / N
    freqs = np.sort(freqs)
    return freqs[0], freqs[1], freqs[2]
