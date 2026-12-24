# IDEA: Real-options value of keeping possibilities open

## 1. Source, and how much I read

Real-options theory in investment under uncertainty (Dixit & Pindyck; McDonald & Siegel; standard treatments of the option value of waiting). I read the core claim that when an action is irreversible and the future is uncertain, the value of keeping the option alive can exceed the value of exercising it immediately, and that greater uncertainty raises the value of waiting. I did not re-derive the full continuous-time free-boundary solutions.

## 2. The idea in three plain sentences

In a song, each formal or harmonic commitment is an irreversible exercise of an option: once the music has landed on a particular path, the alternative paths that were still open are extinguished. While several destinations remain possible, the listener holds a portfolio of open options whose value rises with residual uncertainty. A song can therefore be scored by the value of the options it keeps alive and by the timing with which it finally exercises them, not only by the quality of the path it ultimately chooses.

## 3. Mathematical object

Let the song maintain a set of still-open “destinations” D_t (possible tonal centres, thematic closures, formal landings). Let V(d) be the expected payoff of destination d if chosen. The option value of the current open set is roughly

Ω_t = E[ max_{d ∈ D_t} V(d) ] − max_{d ∈ D_t} E[V(d)]

(or any standard option-value expression that is increasing in the dispersion of the V(d)). The instantaneous contribution to the song’s quantity includes a term proportional to Ω_t while the set remains open, plus the realised V(d*) when a destination is finally exercised. Extinguishing options too early forfeits Ω; keeping worthless options open forever also fails because the exercise payoff never arrives.

## 4. Made-up example worked by hand

Two twelve-bar songs that both end on the same confirmed tonic.

Song Early-commit: bars 1–3 already eliminate every alternative; the remaining nine bars only decorate the single remaining destination. Option value Ω collapses by bar 3 and stays near zero.

Song Options-held: bars 1–8 keep two or three destinations alive with positive probability; the dispersion of their values is high, so Ω stays elevated. Bars 9–12 exercise the best of them. The integral of Ω is substantially larger, and the final exercise still collects a full V(d*).

Under any positive weight on the option-value term, Song Options-held outscores Song Early-commit even though both songs deliver the identical final tonic. A residual or plain-expectation model that only measures distance-to-home or final surprise treats the early collapse of alternatives as neutral or even positive; the real-options term treats it as the destruction of valuable waiting rights.

## 5. What this says about a song that residual and plain expectation cannot say

Residual and expectation evaluate the path that is taken. Real-options thinking evaluates the paths that are *not yet taken* but still could be. Two songs with identical final arrivals and identical total resolution can therefore rank differently according to how long, and how richly, they kept alternative futures alive. The arrow of time is native: an option can only be exercised once, and the value of keeping it open is defined with respect to a future decision that has not yet been made. Reverse the song and every exercised option becomes an opening that the listener never held as an open right; the sequence of Ω_t is different.
