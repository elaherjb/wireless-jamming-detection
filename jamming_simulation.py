#Simulate a sine signal with noise and ....

import matplotlib.pyplot as plt
import numpy as np

S_RATE = 500  # Hz
DURATION = 1.0  # scs
NYQUIST = S_RATE / 2
SEED = 42


def ask(prompt, default, is_valid, hint):
    while True:
        text = input(f"{prompt} [{default}]: ").strip()
        if not text:
            return default
        try:
            value = float(text)
        except ValueError:
            print("  please enter a number")
            continue
        if is_valid(value):
            return value
        print(f"  {hint}")


def ask_freq(prompt, default):
    return ask(prompt, default, lambda f: 0 < f < NYQUIST,
               f"must be between 0 and {NYQUIST:g} Hz")


def ask_strength(prompt, default):
    return ask(prompt, default, lambda a: 0 <= a < float("inf"),
               "must be zero or a positive number")


def power_ratio_db(signal, interference):
    interference_power = np.mean(interference ** 2)
    if interference_power == 0:
        return float("inf")
    return 10 * np.log10(np.mean(signal ** 2) / interference_power)


def amplitude_spectrum(x):
    
    freqs = np.fft.rfftfreq(len(x), 1 / S_RATE)
    amps = np.abs(np.fft.rfft(x)) / len(x)
    end = -1 if len(x) % 2 == 0 else None
    amps[1:end] *= 2
    return freqs, amps


def plot_rows(x_values, rows, xlabel, ylabel, filename, xlim=None):
    fig, axes = plt.subplots(len(rows), 1, figsize=(9, 6),
                             sharex=True, sharey=True)
    for ax, x, (title, y) in zip(axes, x_values, rows.items()):
        ax.plot(x, y, linewidth=0.9)
        ax.set_title(title, loc="left", fontsize=10)
        ax.set_ylabel(ylabel)
        ax.grid(alpha=0.3)
    if xlim:
        axes[0].set_xlim(0, xlim)
    axes[-1].set_xlabel(xlabel)
    fig.tight_layout()
    fig.savefig(filename, dpi=150)


def main():
    sig_freq = ask_freq("signal frequency (Hz)", 10)
    noise_std = ask_strength("noise strength", 0.35)
    jam_freq = ask_freq("jammer frequency (Hz)", 12)
    jam_amp = ask_strength("jammer strength", 0.9)

    rng = np.random.default_rng(SEED)
    t = np.arange(int(S_RATE * DURATION)) / S_RATE

    clean = np.sin(2 * np.pi * sig_freq * t)
    noise = rng.normal(0, noise_std, size=t.shape)
    jammer = jam_amp * np.sin(2 * np.pi * jam_freq * t)

    signals = {
        "clean": clean,
        "with noise": clean + noise,
        "with noise and jammer": clean + noise + jammer,
    }

    print(f"SNR (signal to noise): {power_ratio_db(clean, noise):.1f} dB")
    print(f"SJR (signal to jammer): {power_ratio_db(clean, jammer):.1f} dB")

    plot_rows([t] * len(signals), signals,
              "time (s)", "amplitude", "signals.png")

    spectra = {name: amplitude_spectrum(x) for name, x in signals.items()}
    plot_rows(
        [freqs for freqs, _ in spectra.values()],
        {name: amps for name, (_, amps) in spectra.items()},
        "frequency (Hz)", "amplitude", "spectrum.png",
        # keep both peaks in view
        xlim=min(NYQUIST, max(40, 1.5 * max(sig_freq, jam_freq))),
    )

    print("saved signals.png and spectrum.png")
    plt.show()


if __name__ == "__main__":
    main()
