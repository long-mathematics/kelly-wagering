# The zero-growth threshold and a single occupied betting slot

These two arguments come from the October 24, 2026 discussion of problems 8 and 14. The first concerns a binary wager. The second concerns a renewal model in which an accepted opportunity occupies one slot until settlement. The discussion began with questions on [MathOverflow](https://mathoverflow.net/questions/267875) and [Quantitative Finance](https://quant.stackexchange.com/questions/85781).

## When does twice Kelly reach zero growth?

Let $b>0$ be the net payoff on a win, $q$ the win probability, and $0<q<1$ with $q(1+b)>1$. The expected log growth at stake fraction $x$ is
$$g(x)=q\log(1+bx)+(1-q)\log(1-x).$$
Write $r=[q(1+b)-1]/b$ for its maximizer and $x_0$ for its positive zero. Strict concavity, $g(0)=0$, $g'(0)>0$ and $g(x)\to-\infty$ at the right endpoint give existence and uniqueness of $x_0\in(r,1)$.

The sign of $x_0-2r$ is the sign of $1-2q$. Indeed, $r=q-(1-q)/b<q$, so $2r\ge1$ implies $q>1/2$ and $x_0<2r$. For $2r<1$, put $D(t)=(1+bt)(1-t)$. Differentiation gives $g'(t)=b(r-t)/D(t)$. Pairing $t=r-u$ with $t=r+u$ in the integral gives
$$g(2r)=2b(b-1-2br)\int_0^r\frac{u^2\,du}{D(r-u)D(r+u)}.$$
The denominator is positive and $b-1-2br=(b+1)(1-2q)$. Since $g$ decreases strictly above $r$, the claim follows. At $q=1/2$ the positive root equals $(b-1)/b$.

For fixed $b$ and small positive $r$, the expansion is $x_0=2r+\tfrac23(b-1)r^2+O(r^3)$. To see this, write $x=ry$ and divide $g(ry)$ by $br^2$. Integration of $g'$ gives $y-y^2/2-(b-1)r(y^2/2-y^3/3)+O(r^2)$ uniformly near $y=2$. The derivative of the leading term at $2$ equals $-1$, giving the expansion by implicit differentiation.

## The opportunity cost of tying up one slot

Types $j$ arrive at independent Poisson rates $\lambda_j>0$. While idle, the decision maker sees the type. Accepting it gives an integrable log increment of mean $g_j$ and occupies the slot for a positive time of finite mean $h_j$. Arrivals while occupied are lost. The joint law of gain and duration for each type is independent of the past, scales with wealth through its log increment, and future arrivals are independent. Rejecting leaves the slot immediately available.

For a fixed set $A$ of accepted types, let $\Lambda_A=\sum_{j\in A}\lambda_j$. The mean idle time until an acceptance is $1/\Lambda_A$ and the accepted type has probabilities $\lambda_j/\Lambda_A$. The renewal-reward ratio is therefore
$$r(A)=\frac{\sum_{j\in A}\lambda_jg_j}{1+\sum_{j\in A}\lambda_jh_j},\qquad r(\varnothing)=0.$$
The maximum equals the unique nonnegative root of
$$r=\sum_j\lambda_j(g_j-rh_j)_+.$$
Indeed, maximizing $\sum_{j\in A}\lambda_j(g_j-rh_j)-r$ over subsets gives the right side minus $r$. This continuous function decreases strictly from a nonnegative value to a negative value. At its root, include every type with $g_j>rh_j$ and permit either choice at equality. Sorting the ratios $g_j/h_j$ permits a scan of all prefixes.

The same bound holds for history-dependent decisions at idle arrival epochs. Count an epoch as the wait until the next idle arrival followed by the holding time if accepted. Each epoch begins idle. Conditional on its past, the expected reward minus $r$ times its duration is at most
$$-r/\Lambda+\sum_j(\lambda_j/\Lambda)(g_j-rh_j)_+=0,\qquad \Lambda=\sum_j\lambda_j.$$
The maximizing stationary rule attains equality. Summing bounds the ratio of expected cumulative gain to expected cumulative time over every deterministic number of epochs. Its renewal-reward limit is $r$. Passing to long-run calendar time for other policies requires the usual terminal residual and integrability conditions.

Perturbing the gains changes $r$ by at most $\sum_j\lambda_j|\Delta g_j|$, since the defining function has downward slope at least one in magnitude and the positive part is 1-Lipschitz. On a fixed strict active set $A$, the derivative in an active gain is $\lambda_j/(1+\sum_{i\in A}\lambda_i h_i)$.

## Average-capacity relaxation

For overlapping positions the chat considered the surrogate $\max\sum_j\lambda_j G_j(f_j)$ subject to $\sum_j\lambda_j h_j f_j\le B$. This constraint controls average occupancy. Actual simultaneous positions share wealth and have a pathwise capacity constraint. The October discussion left the approximation error open.

For a binary gain function and an occupancy price $c=\eta h_j$, strict concavity maximizes $g(f)-cf$ at zero when $c\ge br$. Otherwise the unique feasible root of $b(r-f)=c(1+bf)(1-f)$ is
$$ f(c)=\frac{2(br-c)}{b+c(b-1)+\sqrt{[b+c(b-1)]^2-4bc(br-c)}}.$$
At zero price this returns $r$.

Run `python3 verify.py` in this directory. The checker uses exact rational powers to compare growth at twice Kelly to one and exhaustive subsets to verify the acceptance rule. A separate bisection checks the occupancy formula.
