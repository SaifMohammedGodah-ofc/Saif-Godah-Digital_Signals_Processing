# Noise Removal Lab

**Processing Digital Signals: seminar project.** An interactive browser lab that removes noise from audio in two stages and measures the result with the signal-to-noise ratio (SNR).

![pipeline](https://img.shields.io/badge/pipeline-notch%20%E2%86%92%20STFT%20%E2%86%92%20Wiener-ff4f00)

## What it does

1. **Notch filter (time domain):** a second-order IIR notch at 50 Hz and its harmonics, run forwards and backwards (zero phase) to remove mains hum.
2. **STFT:** 512-sample (32 ms) frames, 50% overlap, square-root Hann window, our own radix-2 FFT. Noise spectrum measured from the noise-only lead-in.
3. **Frequency-domain filtering:** spectral subtraction or a Wiener filter with decision-directed SNR estimation.
4. **Inverse STFT:** overlap-add rebuilds the signal (exact reconstruction when nothing is changed).
5. **Evaluation:** `SNR = 10·log10( Σs² / Σ(y − s)² )` dB, spectrograms, average spectra, and playback of every version.

## Results (noisy piano sample, input SNR 5.0 dB)

| Method | Output SNR |
| --- | --- |
| Notch only | 7.7 dB |
| Spectral subtraction | 12.6 dB |
| Notch + spectral subtraction | 13.1 dB |
| Wiener filter | 15.8 dB |
| **Notch + Wiener** | **16.2 dB** |

## Run it

The lab is a single `index.html` with no dependencies. It loads the two WAV files next to it, so serve the folder rather than opening the file directly:

```bash
python -m http.server 8000
# then open http://localhost:8000
```

You can also upload your own audio file inside the lab and add synthetic hum, fan noise or hiss to it.

## Files

| File | Purpose |
| --- | --- |
| `index.html` | The lab: HTML, CSS and JavaScript (FFT, STFT, notch, spectral subtraction, Wiener, SNR, charts) |
| `piano_noisy.wav`, `piano_clean.wav` | Default sample at 16 kHz: noisy version and its clean reference |
| `samples/` | 44.1 kHz test audio (clean piano, clean guitar, noisy piano) and the Python scripts that generated them |
| `Noise_Removal_Lab_Intro.pdf` | One-page project introduction |

All audio is original and synthesized (additive synthesis for piano, Karplus–Strong for guitar).

**Author:** Saif Mohammed Godah
