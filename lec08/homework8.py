import numpy as np

def waveform_to_frames(waveform, frame_length, step):
    N = len(waveform)
    num_frames = 1 + (N - frame_length) // step
    frames = np.zeros((num_frames, frame_length))
    for i in range(num_frames):
        start = i * step
        frames[i, :] = waveform[start:start + frame_length]
    return frames

def frames_to_mstft(frames):
    mstft = np.abs(np.fft.rfft(frames, axis=1))
    frame_length = frames.shape[1]
    if mstft.shape[1] != frame_length:
        mstft = np.concatenate([mstft, mstft[:, -2:0:-1]], axis=1)
    return mstft

def mstft_to_spectrogram(mstft):
    floor = 0.001 * np.amax(mstft)
    safe_mstft = np.maximum(floor, mstft)
    spectrogram = 20 * np.log10(safe_mstft)
    return spectrogram