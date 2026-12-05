import numpy as np

def waveform_to_frames(waveform, frame_length, step):
    frames = np.array([ 
        waveform[m:m+frame_length] 
        for m in range(0, len(waveform)-frame_length, step) 
    ])
    return frames

def frames_to_mstft(frames):
    dft = np.fft.fft(frames, axis=1)
    return np.abs(dft)

def mstft_to_spectrogram(mstft):
    clipped_mstft = np.maximum(0.001*np.amax(mstft), mstft)
    return 20*np.log10(clipped_mstft)


