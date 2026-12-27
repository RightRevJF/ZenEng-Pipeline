# IDEA_capacity_over_rate_is_a_queue_delay_only

## 1. Source and how much was read

Jean-Yves Le Boudec and Patrick Thiran, *Network Calculus: A Theory of Deterministic Queuing Systems for the Internet*, LNCS 2050 (Springer, 2001; online version 2022). I read Chapter 1 sections 1.1–1.4: backlog and virtual delay; arrival curves; service curves; Theorem 1.4.2 (delay bound); Figure 1.10's token-bucket/rate-latency example; and the conditions under which the bounds are tight. Source: https://leboudec.github.io/netcal/latex/netCalBook.pdf

## 2. The idea in three plain sentences

The ratio (C/c) can be a rigorous delay bound, but only if (C) is the maximum burst of a queue of information waiting to be processed and (c) is a guaranteed minimum service rate for that same information. Network calculus derives the worst-case delay from an arrival curve and a service curve; for a burst of (C) bits served at rate (c), the bound is (C/c). The One State currently says Kept grows by *at most* (c), which is an upper bound on service, not a guarantee of service, so it cannot yet claim a maximum delay of 1.7 seconds.

## 3. One formula

Let α be an upper bound on cumulative arrivals and β a lower bound on cumulative service. The deterministic delay theorem is

\[
d_{\max}=h(\alpha,\beta)
=\sup_{s\ge0}\inf\{\tau\ge0:\alpha(s)\le\beta(s+\tau)\}.
\]

For a burst of at most (B) bits and a constant-rate server guaranteed to process at least (c) bits/s, use \(\alpha(t)=B\) and \(\beta(t)=ct\). The horizontal deviation is exactly

\[
d_{\max}=\frac{B}{c}.
\]

More generally, for a token-bucket arrival constraint \(\alpha(t)=B+rt\) and a rate-latency service guarantee \(\beta(t)=c[t-T_0]^+\), if (r\le c), the standard bound is

\[
d_{\max}=T_0+\frac{B}{c}.
\]

The service curve is a lower guarantee on how much work gets done, not an upper limit on how quickly work is allowed to get done.

## 4. A made-up example, worked by hand

Suppose the Open material is genuinely a FIFO backlog of 17 bits waiting to be written into Kept. Suppose further that the writing process is guaranteed to process 10 bits every second while backlog remains, and that new arrivals are bounded by a burst of 17 bits plus a sustained rate no greater than 8 bits/s. The server rate exceeds the sustained arrival rate, and the burst delay bound is

\[
d_{\max}=\frac{17\text{ bits}}{10\text{ bits/s}}=1.7\text{ seconds}.
\]

Under those assumptions, 1.7 seconds is a worst-case time for a bit to clear the queue. A held note or silence lasting at least that long could provide enough service time to clear a full 17-bit backlog, provided no other delay or competing work intervenes.

Now change only the service statement. If 10 bits/s is merely the maximum rate at which Kept is allowed to grow, the system might process 10 bits/s, 1 bit/s, or zero bits/s for an arbitrarily long interval. A 17-bit backlog can then remain for an arbitrarily long time. In that interpretation, 1.7 seconds is only the minimum time needed to write 17 bits at the maximum permitted speed; it is not an upper bound on the time to finish.

## 5. What this says the listener cannot do

It cannot derive a deadline from (C=17) and (c=10) until it defines a queue. The 17 bits must be the backlog of the same information that the (c)-rate service processes; Open and Kept must be linked by a conservation/update rule; and the service must have a guaranteed lower rate. A statement that Kept grows by *at most* (c) does not provide that guarantee.

It must also bound arrivals. If new information enters Open faster than the guaranteed service rate, backlog and delay can grow without bound. With an arrival curve (B+rt), the sustained rate must satisfy (r\le c). FIFO or another explicit scheduling rule is needed if the claim concerns the delay of each item rather than merely the time to empty a total backlog.

Finally, Pending is still a separate uncertainty over readings. Unless its bits are included in the queue or shown to be irrelevant to prediction, clearing Open does not necessarily settle Pending.

## 6. Why it must be so

Network calculus distinguishes two different promises. An arrival curve says how much information may enter over any interval; a service curve says how much information the system is guaranteed to process over any interval. The delay bound is the horizontal separation between those curves. A burst (B) followed by a guaranteed rate (c) takes (B/c) seconds to clear. If (c) is only a maximum allowed rate, the lower service curve may be zero, and the horizontal separation can be infinite.

This is the strongest defensible way to rescue the One State's 1.7-second calculation. It is not a universal lifetime of memory or doubt. It is a queue-drain/processing-delay bound, conditional on treating Open as a work queue and (c) as guaranteed throughput for that same work. If the model adopts that interpretation, it should change “Kept grows by at most (c)” to an explicit service guarantee and specify the arrival envelope and queue discipline.

**Strongest doubt:** the One State currently defines Open as the code length of notes not explained by stored units, and Kept as the code length of the learned store. It has not shown that Open bits are literally queued bits that are transferred one-for-one into Kept. If encoding compresses or reorganizes the notes, the service workload is the resulting code length, not necessarily the Open load. The queue interpretation is a precise possible repair, but it is an additional model, not a theorem already implied by the present definitions.
