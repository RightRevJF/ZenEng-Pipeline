"""pr06_t60.py: PR06 read with the adaptation level's time constant tau = 60 s (the page's second value; pr06/PREDICTION.md)."""
import pr06
pr06.TAU = 60.0
from pr06 import CHANNELS, OF_RECORD, B2, B3_SIGN, analyse, song_cost, place_cost, b3_values
