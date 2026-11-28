"""Smoothers for shape curves, and Schmidt's (2015) 'does it invent humps?' test.

DCT-II low-pass: even-symmetric extension, so no wrap-around pull of the end toward the start.
Fourier (rfft) low-pass: syuzhet's old default; assumes periodicity, so it wraps.
Loess: local linear regression (statsmodels lowess, it=0).
"""
import numpy as np
from scipy.fft import dct, idct, rfft, irfft


def resample(y, n=100):
    y = np.asarray(y, float)
    x0 = np.linspace(0, 1, len(y)); x1 = np.linspace(0, 1, n)
    return np.interp(x1, x0, y)


def dct_smooth(y, k):
    c = dct(np.asarray(y, float), type=2, norm='ortho'); c[k:] = 0
    return idct(c, type=2, norm='ortho')


def fft_smooth(y, k):
    c = rfft(np.asarray(y, float)); c[k:] = 0
    return irfft(c, n=len(y))


def loess(y, frac=0.3):
    from statsmodels.nonparametric.smoothers_lowess import lowess
    x = np.arange(len(y))
    return lowess(np.asarray(y, float), x, frac=frac, it=0, return_sorted=False)


def gauss(y, sigma=5):
    y = np.asarray(y, float); n = len(y)
    x = np.arange(n); out = np.zeros(n)
    for i in range(n):
        w = np.exp(-0.5 * ((x - i) / sigma) ** 2); out[i] = (w * y).sum() / w.sum()
    return out


def n_humps(y, prom=0.05):
    """interior local maxima whose prominence exceeds prom * range."""
    from scipy.signal import find_peaks
    rng = np.ptp(y) if np.ptp(y) > 0 else 1.0
    pk, _ = find_peaks(y, prominence=prom * rng)
    tr, _ = find_peaks(-y, prominence=prom * rng)
    return len(pk), len(tr)


SMOOTHERS = {
    'DCT-II k=4': lambda y: dct_smooth(y, 4),
    'DCT-II k=6': lambda y: dct_smooth(y, 6),
    'DCT-II k=10': lambda y: dct_smooth(y, 10),
    'Fourier k=3': lambda y: fft_smooth(y, 3),
    'Fourier k=6': lambda y: fft_smooth(y, 6),
    'loess 0.3': lambda y: loess(y, 0.3),
    'loess 0.15': lambda y: loess(y, 0.15),
    'Gaussian s=5': lambda y: gauss(y, 5),
}


def synthetic(seed=0):
    x = np.linspace(0, 1, 100)
    rng = np.random.default_rng(seed)
    return {
        'ramp -5..+5 (0 peaks)': (-5 + 10 * x, 0),
        'step at 0.7 (0 peaks)': (np.where(x < 0.7, 0.0, 1.0), 0),
        'late peak at 0.8 (1 peak)': (np.exp(-0.5 * ((x - 0.8) / 0.08) ** 2), 1),
        'ramp + noise sd .1 range (0 peaks)': (-5 + 10 * x + rng.normal(0, 1.0, 100), 0),
        'two peaks .3,.75 (2 peaks)': (np.exp(-0.5 * ((x - 0.3) / 0.06) ** 2) + np.exp(-0.5 * ((x - 0.75) / 0.06) ** 2), 2),
    }


def schmidt_table():
    rows = []
    for name, (y, true_pk) in synthetic().items():
        for sm, f in SMOOTHERS.items():
            ys = f(y)
            pk, tr = n_humps(ys)
            end_err = abs(ys[-1] - y[-1]) / (np.ptp(y) or 1)
            start_err = abs(ys[0] - y[0]) / (np.ptp(y) or 1)
            pkpos = (np.argmax(ys) / 99.0)
            rows.append((name, sm, true_pk, pk, tr, round(start_err, 3), round(end_err, 3), round(pkpos, 2)))
    return rows


if __name__ == '__main__':
    print(f"{'signal':36s} {'smoother':14s} true  peaks troughs startErr endErr argmax")
    for r in schmidt_table():
        print(f"{r[0]:36s} {r[1]:14s} {r[2]:4d} {r[3]:6d} {r[4]:7d} {r[5]:8.3f} {r[6]:6.3f} {r[7]:6.2f}")
