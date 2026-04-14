import numpy as np
from scipy.io import wavfile
import os

def generate_beep(duration=1.0, frequency=800, sample_rate=44100, filename='alarm.wav'):
    """Generates a loud synthetic beep for the alarm."""
    print(f"Generating synthetic beep: {filename}")
    t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)
    # Sine wave
    wave = 0.5 * np.sin(2 * np.pi * frequency * t)
    # Write to 16-bit PCM WAV
    wavfile.write(filename, sample_rate, np.int16(wave * 32767))
    print("Done!")

if __name__ == "__main__":
    generate_beep()
