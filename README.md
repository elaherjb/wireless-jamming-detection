# Wireless Jamming Simulation

A small Python simulation of how noise and a single-tone jammer affect
a sine wave, in both the time and frequency domains.

## Cases

1. Clean signal
2. Signal with Gaussian noise
3. Signal with noise and a jammer

## Usage

```bash
pip install -r requirements.txt
python jamming_simulation.py
```

Enter your own values or press Enter to use the defaults.
Frequencies must be below 250 Hz (half of the 500 Hz sample rate).

## Results

With the default values (10 Hz signal, 12 Hz jammer):

![Time domain](signals.png)

![Spectrum](spectrum.png)

In the spectrum, the jammer appears as a clear second peak next to the
signal, while the noise is spread across all frequencies.

## Limitations

- All signals are simulated, not real radio data.
- Resolution is 1 Hz, so non-integer frequencies leak into nearby bins.
- A jammer at the same frequency as the signal cannot be seen as a
  separate peak.

## Next steps

- Detect the jammer with a threshold on the spectrum
- Try an ML classifier on spectral features
