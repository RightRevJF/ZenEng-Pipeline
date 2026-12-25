"""Research vectors, Job B, 24 Dec: end to end. A made-up song enters ONLY as sound: (length in seconds, pitch in
cents) per note and rests in seconds. The listener finds the beat (the_beat_check), counts lengths in it, finds the
frame (the_frame_check) and counts pitches as steps on it, then reads every ONE_PAGE quantity (one_page_check) and
the ear (the rest and the cost a note). Nothing told but the listener's named constants. Made-up songs only."""
import io, contextlib, sys
from one_page_check import song1, song2, check
from the_frame_check import in_cents, to_steps, ear_from_cents, MAJOR
from the_beat_check import find_beat
def as_sound(song, bpm, frame=MAJOR):
    q = 60 / bpm; sc = in_cents(song, frame)
    return [([(d * q, c) for d, c in ln], r * q) for ln, r in sc]
def listen(sound, name):
    with contextlib.redirect_stdout(io.StringIO()): (sc, P, k, fit), tat = find_beat(sound)
    beats = [([(round(d / P, 6), c) for d, c in ln], round(r / P, 6)) for ln, r in sound]
    steps, cl = to_steps(beats)
    print(f"==== {name}: beat found {P:.3f} s; {len(cl)} pitch classes found")
    check(steps, name, 60 / P); ear_from_cents(beats, name + ", the ear")
if __name__ == "__main__":
    listen(as_sound(song1, 120), "song 1 as sound at 120 bpm"); listen(as_sound(song1, 180), "song 1 as sound at 180 bpm")
    listen(as_sound(song2, 120), "song 2 as sound at 120 bpm")
