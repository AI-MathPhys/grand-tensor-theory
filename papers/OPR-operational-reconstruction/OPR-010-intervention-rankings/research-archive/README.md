# GTT-OPR-010 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Two populations with the same pair histories

Each history has six availability bits in the order $X_1,Y_1,Z_1,X_2,Y_2,Z_2$. Write $s_U=2U-1$. The two laws are

$$
P_\pm(h)=\frac{1}{64}\left[1+\frac{s_{X_1}s_{Z_1}}{25}
\ \pm\ \frac45 s_{X_1}s_{Z_1}s_{X_2}s_{Y_2}s_{Z_2}\right].
$$

All probabilities are positive. Summing over any one of the five variables in the last product eliminates the difference. This proves equality for each pair's full history and for each second-window pair given the entire first window. Separate pair distributions are the observation model. If all records can be joined by identity and time, the six-bit history may already be available.

With $H_1=(X_1,Y_1,Z_1)$ and $w=s_{X_1}s_{Z_1}$, the chance that all three are available next is $q(H_1)=1/8\pm w/[10(1+w/25)]$. The conditional probability of success for either hub in window two is $1/2-q(H_1)$. Subtracting the two probabilities of at least one success gives the signed follow-up statistic in the proposal.

## Observation budget

Let $q_s$ be the conditional triple probability in the group with $D_1=s$. If we know only the first-window law and the conditional second-window pair laws, each $q_s$ ranges from zero to $1/4$ by mixing the even and odd parity distributions. With $w_+=0.13$ and $w_-=0.12$ the sharp contrast interval is $[-0.025,0.0375]$. The particular two populations above also match every four-bit marginal.

For independent samples in the two groups, estimate the unknown term by $w_+\widehat q_+-w_-\widehat q_-$. Its variance is $\sum_s w_s^2 q_s(1-q_s)/n_s$. The maximum occurs at $q_s=1/4$ in both groups. Minimizing this upper bound with $\sum_s c_s n_s=B$ yields the continuous allocation in the proposal. Exact integer enumeration gives 13 positive and 12 negative follow-ups with 25 equal-cost observations. With costs one and four and budget 60, it gives 20 and 10.

This calculation optimizes variance under known group frequencies. The broader research question is the cost of a reliable decision when sampling, linking records and learning group frequencies all consume resources.

## Continuous time

Let every individual have conditional event rate $2a$ and every pair have simultaneous rate $a$ given the entire past. For a predictable $u_t\in[0,a]$, assign each singleton rate $u_t$, each exact pair rate $a-u_t$ and the triple rate $u_t$. The three visible event types for each projected pair have constant rate $a$. Thus the entire pair process law is fixed. Use the same event stream to evaluate both schedules.

Let $D_t$ denote the difference of their cumulative success indicators. With remaining time $s$, the largest expected final difference when only $X$ has succeeded is $e^{-as}$. When only $Y$ has succeeded it is $-e^{-2as}$. In the first case choose $u=a$ to slow the other hub, and in the second choose $u=0$ to accelerate it. When both have succeeded the value is zero.

From the unresolved state, either exclusive success has rate $x=a-u$ and joint success has rate $a$. The proposed maximum solves

$$
V'(s)=-aV(s)+\max_{0\le x\le a}x[e^{-as}-e^{-2as}-2V(s)],\qquad V(0)=0.
$$

Substituting $z=e^{-as}$ and $V=z(1-z)^2/2$ leaves a nonnegative multiplier $z^2(1-z)$ for $x$. Hence $x=a$ attains the maximum. The remaining-time value has nonpositive drift under every admissible rule and zero drift under the displayed rule. Exchanging the hub labels gives the opposite endpoint. The largest advantage in either direction is $2/27$ at $aT=\log 3$.

Writing $N_{XYZ}$ for the triple counting process gives a second observation target. The drift of the difference is $-(2a-u_t)D_{t-}$. Integrating and using the triple compensator gives

$$
\mathbb E D_T=\mathbb E\int_0^T e^{-2a(T-t)}D_{t-}\,dN_{XYZ}(t).
$$

An observer needs to know which policy led immediately before a sampled triple. Evaluating how expensive that information is, compared with recording both endpoints, remains open.

## Evidence and limits

The executed checks cover the two-window probabilities, observation allocations, a discrete dynamic recursion and a Poisson evaluation of both continuous-time extremizers. The sharpness argument awaits independent review. The calculations assume policy-independent availability and do not estimate behavioural effects from observational data.
