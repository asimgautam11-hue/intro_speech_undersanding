import numpy as np
from scipy.signal import lfilter
from numpy.linalg import norm

def VAD(waveform, Fs):
    frame_len = int(0.025 * Fs)
    frame_step = int(0.010 * Fs)

    energies = []
    indices = []

    for start in range(0, len(waveform) - frame_len, frame_step):
        frame = waveform[start:start + frame_len]
        energy = np.sum(frame ** 2)
        energies.append(energy)
        indices.append(start)

    energies = np.array(energies)
    threshold = 0.10 * np.max(energies)
    active = energies > threshold

    segments = []
    i = 0
    while i < len(active):
        if active[i]:
            seg_start = indices[i]
            while i < len(active) and active[i]:
                i += 1
            seg_end = indices[min(i, len(indices)-1)] + frame_len
            segments.append(waveform[seg_start:seg_end])
        else:
            i += 1

    return segments


def segments_to_models(segments, Fs):
    frame_len = int(0.004 * Fs)
    frame_step = int(0.002 * Fs)

    models = []

    for seg in segments:
        seg = lfilter([1, -0.97], 1, seg)
        spectra = []

        for start in range(0, len(seg) - frame_len, frame_step):
            frame = seg[start:start + frame_len]
            windowed = frame * np.hamming(len(frame))
            spec = np.abs(np.fft.rfft(windowed))
            half = spec[:len(spec)//2]
            spectra.append(np.log(half + 1e-8))

        if len(spectra) == 0:
            continue

        model = np.mean(spectra, axis=0)
        models.append(model)

    return models


def recognize_speech(testspeech, Fs, models, labels):
    test_segments = VAD(testspeech, Fs)
    test_models = segments_to_models(test_segments, Fs)

    sims = np.zeros((len(models), len(test_models)))
    test_outputs = []

    for j, tmodel in enumerate(test_models):
        for i, model in enumerate(models):
            sims[i, j] = np.dot(model, tmodel) / (norm(model) * norm(tmodel) + 1e-8)
        best = np.argmax(sims[:, j])
        test_outputs.append(labels[best])

    return sims, test_outputs