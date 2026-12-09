# Shadow settlement volume in an overround market

Working derivation from October 24, 2026. Consider one event with positive probabilities $p_i$, positive state prices $a_i$, book total $A=\sum_i a_i>1$, long-only outcome claims and cash. Start with bankroll $w>0$. Let $c$ be the optimal cash fraction. The single-event result gives $0<c\le1$, the normalized shadow prices $h_i=\min(a_i,p_i/c)$ and optimal terminal wealth $W_i=w p_i/h_i$. The [master record](master-v1.5/kelly_master_research_2026-10-16_v1_5.md) derives the capped shadow in §4.

Define the *shadow settlement volume* as the expected absolute change in wealth under $h$. Its exact value is

$$
\sum_i h_i |W_i-w|=w\sum_i |p_i-h_i|=2w\sum_i(p_i-a_i)_{+}.
$$

The first equality substitutes the wealth formula. The positive and negative parts of $p-h$ have equal total mass because both laws are normalized. For each coordinate $p_i/c\ge p_i$, hence $(p_i-h_i)_{+}=(p_i-a_i)_{+}$. This proves the last equality without solving for $c$.

Writing $m_i=a_i/A$ gives $2wE_A(p\Vert m)$, where $E_A(p\Vert m)=\sum_i(p_i-A m_i)_{+}$ is the hockey-stick divergence. In the fair complete market $A=1$, optimal wealth is $wp_i/a_i$ and the same calculation gives twice bankroll times total variation. The weighting law and the unit of measurement are essential here. Exchange share volume, cash spent on wagers and mean absolute wealth change under the bettor's probabilities are different observables.

For $w=1$, $p=(2/3,1/3)$ and $a=(1/2,2/3)$, isolated cash is $2/3$, optimal wealth is $(4/3,2/3)$ and $h=(1/2,1/2)$. Both sides equal $1/3$.
