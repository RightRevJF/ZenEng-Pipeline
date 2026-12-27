# IDEA: when storage and intake rate determine a retention time

## 1. Source and how much I read

- **Roy Fox and Naftali Tishby, “Bounded Planning in Passive POMDPs” (ICML, 2012).** I read the complete eight-page paper: finite memory-state model; separate memory and sensory information-rate constraints; one-step variational principle; sequential rate-distortion recursion; algorithm and simulations.
  - https://icml.cc/2012/papers/864.pdf
  - https://arxiv.org/abs/1206.6405
- **Roy Fox and Naftali Tishby, “Minimum-Information LQG Control — Part II: Retentive Controllers” (IEEE CDC, 2016).** I read the complete 12-page paper, including the retentive-controller definition, information-rate objective, reduction to memoryless control, optimal-solution structure and mechanical example; I checked the cited supplementary derivation.
  - https://royf.org/pub/pdf/Fox2016LQG2.pdf
  - https://arxiv.org/abs/1606.01947
- **Sekhar Tatikonda and Sanjoy Mitter, “Control Under Communication Constraints” (IEEE Transactions on Automatic Control, 2004).** I read the complete 13-page paper: system and information-pattern definitions, observability and stabilizability lower bounds, encoder constructions, equi-memory condition, quantizer and proofs.
  - https://mitter.lids.mit.edu/publications/106_control_under_comm_IEEEAC.pdf
  - DOI: https://doi.org/10.1109/TAC.2004.831187
- **Little's law.** I checked the conservation proof and steady-state interpretation in Whitt's Columbia lecture notes and the standard queueing formulation.
  - https://www.columbia.edu/~ww2040/4615S15/LittlesLawNotes012715.pdf
  - https://mathworld.wolfram.com/LittlesLaw.html

## 2. The idea in three plain sentences

A finite store and a finite intake rate are independent design limits in general: one bounds the information present at once, while the other bounds information transferred per unit time. They determine a mean retention time only under an additional flow-conservation model in which identifiable information units enter, remain in the store, and leave once; then Little's law gives average stored information = admitted information rate × mean residence time. The data-rate theorem adds a different coupling: a communication rate must outrun the information expansion of an unstable dynamical system, but it does not derive the size of that system's memory.

## 3. One formula

\[
L=\lambda W,\qquad L\le C.
\]

Little's law says average occupancy \(L\) equals admitted throughput \(\lambda\) times mean residence time \(W\). If the store averages its full 17-bit occupancy and admits a conserved stream at the full 10 bits/s, then

\[
W=\frac{L}{\lambda}=\frac{17\text{ bits}}{10\text{ bits/s}}=1.7\text{ s}.
\]

This is a special case, not a universal consequence of the two limits. If the channel's maximum is \(c=10\) bits/s but the actual admitted throughput is \(\lambda<10\), then the law gives \(W=L/\lambda\), not \(L/c\). A finite memory alphabet also gives a per-update bound: if \(|\mathcal M|\le 2^C\), then \(I(M_{t-1},O_t;M_t)\le H(M_t)\le C\). For updates every \(\Delta t\) seconds over a channel of rate \(c\), the information entering one update is bounded by \(\min(C,c\Delta t)\). This is a compatibility bound, not a law that makes \(C=cT\).

## 4. One made-up example worked by hand

Imagine a literal queue of individually identifiable one-bit tokens. Ten new tokens are admitted every second. Tokens are neither compressed nor combined; each remains in the store until removed; the system has reached a steady regime. If the average number of tokens in the store is 17, then

\[
17=10W,\qquad W=1.7\text{ seconds}.
\]

That is a valid derivation of the *mean* time a token spends in this particular store. It is not a 1.7-second deadline for every token.

Now reserve one of the 17 bits as a permanent summary flag, which can remain unchanged for a minute or for the whole song. Use the other 16 bits as a rotating buffer for incoming tokens. The flag is not an item in the conserved arrival/departure stream; the buffer is. The same total 17-bit room and 10-bit/s intake do not prevent one piece of information from remaining unsettled far longer than 1.7 seconds.

Likewise, if the channel can carry 10 bits/s but the system admits only 2 bits/s, a full 17-bit average occupancy gives \(W=17/2=8.5\) seconds under the same flow assumptions. The relevant rate is actual admitted throughput, not maximum channel capacity.

## 5. What it says that the listener cannot

Fox and Tishby's 2012 sequential rate-distortion paper explicitly distinguishes the two routes into a memory update. The previous memory \(M_{t-1}\) carries old information forward; the new observation \(O_t\) contributes fresh information. They impose separate average information-rate limits \(R_M\) and \(R_S\), while the memory state belongs to a finite alphabet. These are independent constraints determining the best achievable distortion for a specified world model and cost function; the alphabet size is not derived from either rate.

Fox and Tishby's 2016 retentive-controller paper considers a different architecture: one shared internal channel carries both the previous memory and the new observation into the next memory/action state. It explicitly treats memory as a channel from the past self to the future self. In the discrete version, a memory with at most \(2^r\) states passes at most \(r\) bits through an update. But this is a per-step information bound, not a universal storage lifetime. The worked solution is linear-Gaussian, time-invariant, quadratic-cost control, not a theorem about musical perception.

Tatikonda and Mitter's data-rate theorem is a genuine theorem tying communication rate to the dynamics of the system being controlled. For a discrete-time linear plant \(x_{t+1}=Ax_t+Bu_t\), their necessary lower bound for asymptotic observability and stabilizability is

\[
R>\sum_{|\lambda_i(A)|>1}\log_2|\lambda_i(A)|
\quad\text{bits per time step},
\]

under the paper's stated controllability, observability and information-pattern assumptions; for the co-located encoder class they also show sufficiency above the bound. The channel must keep up with the expansion of uncertainty in unstable modes. This couples rate to *dynamics*, not to a finite memory capacity. Their theorem does not impose a 17-bit total bound on the history of transmitted symbols.

The answer is therefore conditional:

- **Without a flow model:** 17 bits and 10 bits/s are independent parameters. Their quotient has units of seconds, but dimensional consistency does not make it a retention time.
- **With conserved bit-tokens, steady state, full average occupancy and full admitted throughput:** Little's law gives a *mean* residence time of 1.7 seconds.
- **With an unstable process of known dynamics:** a data-rate theorem can impose a minimum communication rate, determined by the process's expansion.
- **With a finite memory alphabet updated every \(\Delta t\):** the information entering one update cannot exceed either the state-entropy bound \(C\) or the channel budget \(c\Delta t\). This limits per-update information, not the age of a retained summary.

There is an additional mismatch in the current THE ONE STATE page. Its 17-bit \(C_{\rm hold}\) bounds the dearest **Open** among the readings currently held; Pending is explicitly outside that bound. Its \(c\) bounds the growth of **Kept**, the code length of the store. Those are not yet shown to be the occupancy and throughput of one conserved stream. One is a bound on open explanatory material in the present; the other is a bound on the rate at which stored code grows. Little's law cannot be applied until the project defines what counts as an arriving information item, what counts as its departure, and whether both quantities measure the same flow.

The strongest conclusion is not that 1.7 seconds is false. It is that the current page has not derived it. The equality \(C_{\rm hold}=cT\) is presently an identification by definition or proposed calibration; it is not a consequence of sequential rate-distortion theory, the retentive-controller result, or the data-rate theorem.

## 6. Why it must be so

Little's law follows by counting bit-time. Over a long interval, add up the time each admitted bit spends in the store. That total equals the area under the curve giving the number of bits present at each instant. Divide by the interval: the area per second is average occupancy \(L\), while the same total divided by the number of admitted bits is average residence time \(W\), and the number admitted per second is \(\lambda\). Therefore \(L=\lambda W\). The proof requires a countable flow of items with arrivals and departures and finite long-run averages. It does not apply merely because a representation has a code length measured in bits.

The data-rate theorem has a different proof mechanism. Under linear dynamics, uncertainty in an unstable eigendirection expands by the corresponding eigenvalue on each time step. The number of distinguishable state regions needed to keep estimation error bounded therefore grows exponentially. A channel carrying \(R\) bits per step can distinguish at most \(2^{RT}\) message histories over \(T\) steps. Comparing these growth rates yields the lower bound by the sum of positive logarithms of unstable eigenvalue magnitudes. No memory-capacity term appears because the result concerns the information that must cross the channel over time to track the plant.

For the listener, the missing premise is a conservation or dynamical law connecting the two proposed resources. One possible premise would say that every bit admitted at rate \(c\) enters the bounded present, occupies one unit of its 17-bit capacity, and is removed exactly once when a doubt is settled. If true in a stationary regime, Little's law would give a mean lifetime of 1.7 seconds when the present is full and the admitted rate is 10 bits/s. But the current listener stores compressed units, carries summaries, revises readings, and distinguishes Open from Kept and Pending. Information can be transformed, merged, retained selectively, or represented by a short code. Those operations violate the simple one-bit-token assumptions unless their accounting is explicitly defined.

**Strongest doubt:** even if the 17/10 ratio can be justified as a mean turnover time, the listener's central rule needs to say whether every unresolved doubt must be settled by that mean, whether only a fraction are expected to be settled, or whether 1.7 seconds is merely a characteristic turnover scale. Little's law cannot turn a mean into a deadline. The project must not silently make that leap.
