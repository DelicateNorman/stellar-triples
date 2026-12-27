# Resolving stellar images with identical two-photon data

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. Why compare the two orders separately?

For a narrow band of chaotic light, a pair of telescopes in an ideal intensity interferometer measures a squared Fourier amplitude. With three telescopes the extra term in the zero-delay correlation measures the **real part** of a triple product [1,2]. This distinction matters near the diffraction limit. The closure phase may be tiny and it enters through a cosine, not a signed phase measurement.

We ask about the resolution of the residual ambiguity **after the entire pair signal is fixed**. Three-photon correlations can be much harder to measure than pair correlations [1]. Exact pair data give a limiting experiment in which only third-order precision is at issue. We compare with the experiment where both orders have the same absolute tolerance. These are deterministic distinguishability questions, not statistical predictions about integration times.

- We give explicit positive images with identical pair signals. Under contraction by a factor $h$, two such images with $n$ sources each can stay a distance of order $h$ apart while differing in their triple data by only order $h^{2n}$.
- We show this power is optimal on a grid of $n$ consecutive sites, for a broader class of factorizations, and unconditionally up to three sources. For general positions we give a finite moment reduction.
- With comparable errors in the two orders we obtain a different sharp power, $4n-4$ for $n\ge3$. Its lower example does not keep the pair data fixed.

The open issue is whether arbitrary off-grid positions, repeated distances or several scales of coalescence make the first experiment worse than our grid examples.

\newpage

## 2. Model and proposed question

Let $\mu$ be a probability measure on the closed unit disk of $\mathbb R^2$ with at most $n$ atoms and barycenter zero. Its atoms represent unresolved point sources and their masses give relative flux. We impose no positive lower bound on flux or separation. Use dimensionless sky and baseline coordinates. Define
$$
 \begin{aligned}
 V_\mu(t)&=\int e^{i t\cdot x}\,d\mu(x),&
 P_\mu(t)&=|V_\mu(t)|^2,\\
 B_\mu(s,t)&=V_\mu(s)V_\mu(t)V_\mu(-s-t),&
 T_\mu(s,t)&=\Re B_\mu(s,t).
 \end{aligned}
$$
Use $|t|\le1$ for $P$ and $|s|,|t|,|s+t|\le1$ for $T$. Norms of the data are suprema on those sets. In the ideal thermal, single-polarization model the normalized second-order correlation is $1+P$ and the third-order correlation is $1+P(s)+P(t)+P(s+t)+2T(s,t)$ [1, Eqs. (4)–(7)].

Centering fixes translation. Write $\nu^-$ for inversion through the origin. Use
$$
 d(\mu,\nu)=\min\{W_1(\mu,\nu),W_1(\mu,\nu^-)\},
$$
where $W_1$ is the minimum of $\int |x-y|\,d\pi(x,y)$ over couplings of the two brightness distributions. The data cannot distinguish $\nu$ from $\nu^-$.

**For every integer $n\ge4$, does there exist a finite $C_n$ such that**
$$
  P_\mu=P_\nu\quad\Longrightarrow\quad
  d(\mu,\nu)^{2n}\le C_n\|T_\mu-T_\nu\|_\infty                    \tag{1}
$$
**for all such pairs?** A disproof needs some fixed $n$ with unbounded ratio, not just constants growing with $n$. An equivalent polynomial question appears in §7. We do not assume individually labeled sources or known positions.

\newpage

## 3. Results and notation

Write $E=\|T_\mu-T_\nu\|_\infty$, $D=\|P_\mu-P_\nu\|_\infty$ and $e=D+E$. Set
$$
   U_n(\epsilon)=\sup_{D=0,\ E\le\epsilon} d,\qquad
   A_n(\epsilon)=\sup_{e\le\epsilon} d.
$$
Here and below constants in $\lesssim$ and $\asymp$ may depend on $n$. The following bounds concern $\epsilon\downarrow0$ for fixed $n\ge3$.

**Theorem I (exact pair signal).**
$$
   \epsilon^{1/(2n)}\ \lesssim\ U_n(\epsilon)\
             \lesssim\ \epsilon^{1/(4n-4)}.
$$
The lower bound is attained in order on a line with $n$ equally spaced positions per image. For images on a common step grid with span at most $n-1$ steps, allowing independent translations, the stronger upper bound $d^{2n}\lesssim E$ holds when $D=0$. It holds also for a class of signed convolution factors specified in §9. For $n=3$ it holds without further hypotheses.

**Theorem II (both signals perturbed).**
$$
                       A_n(\epsilon)\asymp\epsilon^{1/(4n-4)}.
$$
This gives the upper bound in Theorem I. The lower examples in Theorem II have $D$ of order $\epsilon$, so they cannot answer (1).

We will use the notation $m_j(\alpha)=\int x^j\,d\alpha(x)$ in dimension one. On the line $V$ uses $tx$ for the phase and inversion is $x\mapsto-x$. All intervals or disks used for the sources and data are closed. Data comparison is on a continuum of baselines, including arbitrarily short ones. We also give an equivalent test using finitely many ordinary moments.

\newpage

## 4. Reduction from the sky to a line

Take $K=2n^2+1$ unit vectors with angles $j\pi/K$, $0\le j<K$. For a given pair of images, form the list of nonzero $x-y$ and $x+y$ for atoms $x$ of $\mu$ and $y$ of $\nu$. There are at most $2n^2$ such vectors. Each rules out at most one projection direction by the condition
$$
      |v\cdot z|<\sin(\pi/(2K))|z|.
$$
Indeed the excluded angles modulo $\pi$ form an open arc of length $\pi/K$ about the perpendicular. Thus some direction preserves all cross distances for both comparisons to within a factor $c_n=\sin(\pi/(2K))$ from below.

For this $v$, let $\mu_v,\nu_v$ be the projected probability measures. A coupling after projection can be lifted to the original measures by using the conditional distributions at each pair of projected atoms. Every original distance in the coupling is at most $c_n^{-1}$ times the projected distance. This works also with the second measure inverted. Hence
$$
          c_n d(\mu,\nu)\le d(\mu_v,\nu_v)\le d(\mu,\nu).
$$
No assertion about the ability to identify individual atoms of either projection is necessary.

The projected signals are restrictions to the collinear baselines in that direction. Their discrepancies are no larger, and exact pair agreement is preserved. This suffices to pass all uniform upper bounds from the line to the disk. In fact, for those bounds only the $K$ directional scans are needed, and the proof in §6 will only need triples $(t,t,-2t)$ within each scan.

Conversely embed any two one-dimensional sources on the same diameter. Both distances are preserved and every admissible sky triangle projects to an admissible line triple. All line data also occur in the disk. Thus the data errors are unchanged. The powers for the two problems agree, including the open assertion (1).

\newpage

## 5. A uniform estimate for exponential sums

On a fixed nontrivial interval $I$ about zero, let $f$ be a complex linear combination of at most $N$ exponentials $e^{i\omega t}$, $|\omega|\le M$. For $N,M$ fixed there are uniform equivalences
$$
       \|f\|_{\infty,I}\asymp\max_{0\le j<N}|f^{(j)}(0)|.
$$
Every other fixed derivative at zero is bounded by a constant times that same norm. Moreover for any two such functions
$$
       \|f\|_{\infty,I}\|g\|_{\infty,I}
                    \lesssim \|fg\|_{\infty,I}.                       \tag{2}
$$
In particular no spacing of the frequencies is required. The estimates allow different fixed bounds for the two functions by taking the larger ones.

To prove this, pad the frequency lists with zeros and use the monic equation
$$
               \prod_{j=1}^N(\partial_t-i\omega_j)f=0.
$$
The companion matrices vary in a compact set. From the matrix exponential representation, solutions depend continuously on the matrix and the vector of initial derivatives through order $N-1$, uniformly on the interval, as do any fixed derivatives. For initial vectors of maximum norm one the solution set is compact and contains no identically zero function, even at coincident frequencies. This proves the norm assertions by homogeneity.

After normalization by sup norm the solutions thus lie in a compact set of nonzero analytic functions. On its square, the continuous norm of the product has a strictly positive minimum by the identity principle. This proves (2); it also holds trivially if a factor is zero.

We will apply (2) to the two possible signs of the missing imaginary component. They need not be maximal at the same baseline. Treating the sign independently at each baseline would lose the needed uniform control.

\newpage

## 6. Observable bounds on oriented moments

For line images write $\nu_1=\nu$, $\nu_2=\nu^-$ and
$$
       H_i=\max_{1\le j\le 2n-1}
                  |m_j(\mu)-m_j(\nu_i)|,\qquad i=1,2 .
$$
We claim
$$
      H_1H_2\lesssim e,\qquad
      |m_j(\mu)-m_j(\nu)|\lesssim e\quad
                         (2\le j\le 2n,\ j\text{ even}).              \tag{3}
$$

Set $I_\mu(t)=\Im B_\mu(t,t)$ on $[-1/2,1/2]$. Since
$$
       I_\mu(t)^2=P_\mu(t)^2 P_\mu(2t)-T_\mu(t,t)^2,
$$
the product $(I_\mu-I_\nu)(I_\mu+I_\nu)$ has norm $O(e)$. Each factor has at most $4n^3$ exponential terms and frequencies bounded by four. By (2) the product of their norms is $O(e)$. Thus for $b_i=\|B_\mu(t,t)-B_{\nu_i}(t,t)\|_\infty$ we have $b_1 b_2\lesssim e$ by also using the real data, since all terms are bounded.

By §5 the differences of any fixed jets of these complex products are $O(b_i)$. The same holds for their logarithms at zero, taken with constant term zero: each jet is a polynomial in uniformly bounded jets of the product. Locally,
$$
       \log B_\alpha(t,t)=2\log V_\alpha(t)+\log V_\alpha(-2t).
$$
For every degree $j\ge2$ the multiplier $2+(-2)^j$ is nonzero. The first derivative vanishes by centering. Exponentiation therefore gives differences of every fixed moment of $\mu,\nu_i$ of size $O(b_i)$, proving the first estimate.

Finally $(\Re V)^2=P-(\Im V)^2$ on the real axis. Each fixed jet difference of $P$ is $O(D)$ by §5. For the imaginary squares factor their difference as above and use the $O(b_i)$ jet bounds with both signs. Taking the square root at one gives the even estimate, since the real part generates the even moments.

\newpage

## 7. An equivalent finite problem

In dimension one the converse holds in the form
$$
                     E\lesssim H_1 H_2+D.                            \tag{4}
$$
In fact $\|V_\mu-V_{\nu_i}\|_\infty\lesssim H_i$ by §5 with $N=2n$. Write $X=B_\mu(s,t)$, $Y=B_\nu(s,t)$ at any admissible triple. Then $|X-Y|\lesssim H_1$ and $|X-\bar Y|\lesssim H_2$. Also $|X|\ge\cos^3(1)>0$ by the support bound. Now use
$$
      (X-Y)(X-\bar Y)=2X(\Re X-\Re Y)+|Y|^2-|X|^2 .
$$
The last difference is $O(D)$ by the product formula for the squared amplitudes. This proves (4).

Thus, for $D=0$, $E\asymp H_1H_2$. In particular the exact combined signals identify the image up to inversion by the finite moment argument in §5. The condition $D=0$ is equivalent to
$$
               \mu*\mu^-=\nu*\nu^-                                  \tag{5}
$$
since $P$ is the transform of this weighted difference distribution. Equality of its moments through $2n^2-1$ suffices by §5. The term *homometric* refers here to (5), including weights.

Combining with §4, the question is precisely whether
$$
                       d^{2n}\lesssim H_1H_2                         \tag{6}
$$
holds for centered line images subject to (5). This version uses only real polynomial operations and order comparisons at each fixed $n$. For instance, in each ordering of the combined support the transport cost is the sum over successive gaps of the gap length times the absolute cumulative mass difference. This follows by moving unmatched mass across each gap monotonically, which meets the lower bound from net flux across that gap. Thus a proposed inequality for fixed $n$ could in principle be checked by real quantifier elimination. There is no fixed minimum separation built into this reduction.

\newpage

## 8. Transport from moments with and without a fixed span

For a real signed line measure $\alpha$ of total mass zero, set
$$
          \|\alpha\|_{\rm tr}=\int_{\mathbb R}
                      |\alpha((-\infty,t])|\,dt .
$$
It equals $W_1$ for a difference of probabilities as in §7. It is subadditive and translation invariant, so convolution with a signed atomic measure multiplies it by at most the latter's total variation norm.

Suppose $\alpha$ has at most $k\ge2$ support points, in a bounded interval, and bounded total variation. Put $H=\max_{1\le j\le k-1}|m_j(\alpha)|$. With constants allowed to depend on those bounds and $k$,
$$
   \|\alpha\|_{\rm tr}^{k-1}\lesssim H.
$$
This is the moment comparison mechanism of [6, Proposition 1]. We will also need the following refinement. If $k\ge3$ and the **combined node list used for interpolation** has diameter at least one, then
$$
                       \|\alpha\|_{\rm tr}^{k-2}\lesssim H.            \tag{7}
$$
This list may include zero-weight nodes provided there are at most $k$ distinct nodes.

Indeed write $d_0=\|\alpha\|_{\rm tr}>0$. Choose a gap of length $l$ across which absolute cumulative mass $a$ satisfies $al\ge d_0/(k-1)$. Then $l\gtrsim d_0$. Interpolate values one to its left and zero to its right in Newton form on the ordered nodes. Divided differences of positive order vanish on one side alone, and for mixed blocks of order $r$ they are bounded by $(2/l)^r$ by the recursion. Thus the polynomial has ordinary coefficients $O(l^{-(k-1)})$. With full diameter at least one the top division uses that diameter, giving instead $O(l^{-(k-2)})$ for all coefficients. Bounded node locations control the Newton basis expansion. Integrating gives $a\lesssim H l^{-(k-1)}$ or $H l^{-(k-2)}$, respectively. Multiply by $l$ and use the lower bound on $l$ to conclude.

\newpage

## 9. A class where the proposed power is sharp

Suppose in one dimension the pair can be written
$$
         \mu=A*B,\qquad \nu=A*B^-,                                   \tag{8}
$$
for real signed atomic factors of mass one having $r,s$ atoms, respectively, where $r+s\le n+1$. The centering of the two products forces each factor to have first moment zero. If necessary one can first translate factors to center them when the input products are specified only up to translation.

The total variations of both factors are bounded in terms of $n$ alone. In fact the variation of the convolution is bounded below by a positive constant times the product of the variations. To see this, normalize both coefficient lists to have absolute sum one. There are only finitely many partitions of the $rs$ pairs into classes giving equal sums of positions. For any such realizable partition fix representative positions. The sum of the absolute values of the class sums of products is continuous on the compact normalized lists. It cannot be zero: the lowest surviving positions have a unique lowest sum. Now take the minimum over partitions. Since the original convolution is a probability and each factor has mass one, the assertion follows. Also the support diameters add by the same extremal argument, so each is at most two. Zero first moment and bounded variation now bound all locations: subtract any one location from every atom and compute the change of first moment.

The discrepancy $H_1$ controls moments of $B-B^-$ through $2s-1$, by dividing the series of $V_\mu-V_\nu$ by that of $V_A$ at zero. Indeed the divisor has constant one and uniformly bounded jets. Likewise $H_2$ controls moments of $A-A^-$. If either factor has one atom then $d=0$. Otherwise §8 and convolution give
$$
              d^{2s-1}\lesssim H_1,\qquad d^{2r-1}\lesssim H_2 .
$$
Taking the product proves (6), since $2r+2s-2\le 2n$ and $d\le2$. This includes every positive factorization (8): the sumset has at least $r+s-1$ points by taking an increasing path along the two sorted lists, and positivity prevents cancellation.

\newpage

## 10. Consequences for grid images and for three sources

Suppose (5) holds for two images each lying on at most $n$ consecutive sites of the same step size, with arbitrary translations and gaps allowed. Remove the translations by moving the leftmost occupied sites to zero. The rightmost occupied indices coincide since the largest difference is shared. Denote that index by $k\le n-1$ and write $U,V$ for the two real brightness polynomials in the step variable, of degree $k$ with nonzero constant terms.

The usual spectral factor argument [4] here takes a simple form. For a polynomial $F$ write $F^*(z)=z^{\deg F} F(1/z)$. From $UU^*=VV^*$, divide out a real greatest common divisor $G$ and its reciprocal. Writing $U=GB$, $V=GC$, we get $BB^*=CC^*$ with $B,C$ coprime of the same degree. Thus $B$ divides $C^*$, and they are proportional. Normalize $G(1)=1$, so $B(1)=C(1)=1$ and $B=C^*$. Interpreting coefficients as signed weights and recentering the factors gives (8), since reversing coefficients effects inversion and translation. The sum of the two factor support counts is at most $k+2\le n+1$.

For at most three atoms on the line, the set of positive differences determines the following cases. With no differences the image is fixed; with one, the product of the two masses and their sum fix them up to reversal. Two distinct positive differences require a three-site arithmetic progression, handled above. With three distinct positive differences the two shorter lengths are the adjacent spacings, in either order. In that ordering all three pairwise mass products are known from (5), which recovers the positive individual masses.

Consequently $U_3(\epsilon)\lesssim \epsilon^{1/6}$ also on the sky by §4. For one or two atoms the corresponding exact-pair ambiguity vanishes. Generic uniqueness results for sparse sources [5] do not treat the worst case in (1), which includes repeated differences.

\newpage

## 11. Positive factors with delayed odd terms

For each integer $r\ge2$ consider the $r$ unit-spaced positions
$$
                 x_j=j-(r-1)/2-1/6,\qquad 0\le j<r.
$$
Their magnitudes are nonzero and distinct. In order of increasing magnitude the signs alternate: for odd $r$ the list begins $-1/6,5/6,-7/6,\ldots$, and for even $r$ it begins $1/3,-2/3,4/3,\ldots$. Set
$$
       b_j=\frac{1}{x_j\prod_{l\ne j}(x_j^2-x_l^2)},\qquad
       A_r=\frac{1}{\sum_j b_j}\sum_j b_j\,\delta_{x_j}.
$$
The product without $x_j$ alternates in sign in that same order. All $b_j$ therefore have one sign and the normalized weights are strictly positive.

Comparing leading coefficients in Lagrange interpolation of powers $y^k$ on the nodes $x_j^2$ gives
$$
     \sum_j b_j x_j^{2k+1}=
          \begin{cases}
           0& 0\le k\le r-2,\\
           1& k=r-1.
          \end{cases}
$$
In particular $A_r$ is centered and its first nonzero odd moment has order $2r-1$.

Use any $r,s\ge2$ with $r+s=n+1$. Take
$$
                \mu=A_r*A_s,\qquad \nu=A_r*A_s^- .
$$
Each has exactly $n$ sites and (5) holds. By mass one, convolution preserves the first differing moment of two factors. The first differences between $\mu$ and $\nu,\nu^-$ have orders $p=2s-1$, $q=2r-1$, respectively. Thus neither comparison is equality. Apply a common contraction so both supports lie in the unit interval $[-1,1]$. These orders persist, and $p+q=2n$.

\newpage

## 12. What contraction does to a fixed pair

Consider any fixed nontrivial line pair with (5). The first moment orders $p,q$ at which the two oriented comparisons differ are both odd: a first even difference of transforms would survive with multiplier two in $V(t)V(-t)$. They are at least three by centering, and at most $2n-1$ by §5.

Upon scaling the positions by $h\downarrow0$, $H_1\asymp h^p$, $H_2\asymp h^q$, with constants here allowed to depend on the pair. Thus §§6–7 give
$$
                   E(h)\asymp h^{p+q},\qquad d(h)=h d(1).
$$
For §11 take $h$ a sufficiently small constant times $\epsilon^{1/(2n)}$. This proves the lower bound of Theorem I. More generally any example with $p+q>2n$ would refute (1). Checking only fixed-shape examples cannot prove a uniform bound when the shapes themselves may vary with $h$.

One can see the leading difference directly on $(t,t,-2t)$. Let $X,Y,Z$ be independent positions of law $\alpha$ and $L_j(\alpha)=\mathbb E(X+Y-2Z)^j$. Put $\Delta_p=m_p(\mu)-m_p(\nu)$ and $\Sigma_q=m_q(\mu)+m_q(\nu)$. All even $L_j$ agree below $p+q$, while
$$
 L_{p+q}(\mu)-L_{p+q}(\nu)
   =\tfrac12\binom{p+q}{p}(2-2^p)(2-2^q)\Delta_p\Sigma_q .
$$
Indeed with $X_0=B_\mu(t,t)$, $Y_0=B_\nu(t,t)$, (5) makes the last difference of squared moduli in §7 zero. The first coefficients in $X_0-Y_0$ and $X_0-\bar Y_0$ are $i^p(2-2^p)\Delta_p/p!$ and $i^q(2-2^q)\Sigma_q/q!$. Multiply and divide by $2X_0$, whose constant term is two. This is an independent way to check the leading order by summing over triples of atoms.

\newpage

## 13. Why the factor count matters

Take the coefficient lists on sites $0,\ldots,4$,
$$
       (1,4,3,0,4),\qquad(2,5,0,3,2),
$$
each divided by twelve. They are the products of the signed list $(1,2,-1,2)$ with $(1,2)$ and $(2,1)$, respectively, with the same normalization. This verifies exact agreement of the pair signals. After centering and scaling by $6/13$ the two measures in **gap.json** have distance $3/13$ and $p=q=3$. This is not a violation of (1).

Nevertheless these four-source images are neither covered by the four-site grid argument nor obtainable from a nontrivial convolution of **positive** factors as in (8). The first support $\{0,1,2,4\}$ is not an arithmetic progression, and its first and last points do not sum to the sum of the two inner ones. Two two-point sets would have a centrally symmetric sumset. For a two-point set and a three-point set to give four sums, the three-point set and a translate by the two-point spacing must overlap in two points. That forces an arithmetic progression of that spacing and four equally spaced sums. Larger positive factors are excluded by cardinality. A one-point factor gives only identical or inverted images.

In fact any signed representation (8) with $r+s\le5$ and $r,s\ge2$ also fails here. A two-by-two product with four occupied sums has no cancellations. In a two-by-three product, if the six sums are all distinct they are all occupied. If there are five distinct sums, one repeated sum would have to cancel. The factors must have their endpoint coefficients of the same sign within each factor, since all four products of endpoints must be positive in the two orientations. The two-point coefficients then have one sign. A three-point middle coefficient of the opposite sign produces two negative products, at distinct sums, impossible with only one repeat. With four distinct sums the arithmetic-progression argument already excludes the support.

\newpage

## 14. Unequal precision and the top odd moment

We now prove the upper bound of Theorem II on the line. A direct application of §8 with $2n$ nodes gives $d^{2n-1}\lesssim H_i$ for each orientation. Equation (3) would then give only $d^{4n-2}\lesssim e$. To gain two powers one must handle the possibility that both oriented discrepancies come mainly from the very last odd moment.

Here is the extra moment inequality needed. Let $\mu,\nu$ be centered probabilities on $[-1,1]$ with at most $n$ atoms each. Put $k=2n-1$ and use $D_j=m_j(\mu)-m_j(\nu)$, $S_j=m_j(\mu)-m_j(\nu^-)$. In particular $D_j=S_j$ at even orders. Define
$$
    R_0=\max_{\substack{2\le j\le k+1\\j\ {\rm even}}}|D_j|
       +\max_{\substack{1\le i,j\le k\\i+j\le 2k-2}} |D_i S_j|.
$$
We will show
$$
                    |D_k S_k|\lesssim R_0.                          \tag{9}
$$
All remaining products $|D_i S_j|$ for $1\le i,j\le k$ are then controlled by $R_0$: the only omitted degree $2k-1$ uses an even order and the other factor is bounded. Consequently $H_1H_2\lesssim R_0$.

The importance of (9) is its behavior under spatial rescaling. Every term of $R_0$ costs at most $2k-2=4n-4$ powers under magnification, including the single even moments since $k+1\le 2k-2$. A bound on the product of highest odd moments only in the original units would cost $4n-2$ powers.

\newpage

## 15. Removing the highest product: orthogonality

Choose monic real polynomials $Q_\mu,Q_\nu$ of degree $n$ vanishing on the corresponding supports, using each distinct point once and padding with zero roots. Write $t_\mu,t_\nu$ for the sums of their roots, so the second coefficients are $-t_\mu,-t_\nu$. Use
$$
       Q_{\nu^-}(x)=(-1)^n Q_\nu(-x).
$$
All coefficients are bounded solely in terms of $n$. If either measure has fewer than $n$ points, there is a monic polynomial of degree $k=2n-1$ with bounded coefficients vanishing on the union of the two supports. Integrating against $\mu-\nu$ bounds $|D_k|$ by a constant times the largest discrepancy below order $k$. Multiplying by $|S_k|$ proves (9), using the even term when the lower order is $k-1$.

Assume both measures have $n$ distinct atoms. For $\mu$ take monic orthogonal polynomials $P_j$ of degree $j$, $0\le j<n$. The inner product on these degrees is positive definite. Put $h_j=\int P_j^2\,d\mu$ and $h=h_{n-1}$. Then
$$
                   0<h\le h_j\le 1.
$$
Indeed $P_j$ minimizes squared norm among monic polynomials of its degree; compare with $xP_{j-1}$. All coefficients are uniformly bounded: minimizing polynomials have roots in $[-1,1]$, since moving any outside root to its nearest point there reduces the norm (nonreal roots moved in conjugate pairs, and not all atoms can be zeros).

Use $P=P_{n-1}$. By monicity and orthogonality,
$$
    \int Q_{\nu^-} P\,d(\mu-\nu^-)
       =\int (Q_{\nu^-}-Q_\mu)P\,d\mu
       =h(t_\mu+t_\nu).
$$
The test polynomial is monic of degree $k$, so
$$
       |S_k-h(t_\mu+t_\nu)|\lesssim\max_{1\le j<k}|S_j| .           \tag{10}
$$

\newpage

## 16. Removing the highest product: parity

A further consequence of orthogonality is
$$
     h\,\|Q_\mu-Q_{\nu^-}\|_{\rm coef}\lesssim H_2,
$$
with the maximum coefficient norm. Indeed expand the difference in $P_0,\ldots,P_{n-1}$. Each coefficient of this expansion is
$$
     -\frac1{h_j}\int Q_{\nu^-}P_j\,d(\mu-\nu^-),
$$
and the numerator is bounded by a constant times $H_2$ since the degree is at most $k$. Use $h\le h_j$ and bounded coefficients of the $P_j$. Thus no lower bound on the smallest mass or on the moment matrix is needed.

The polynomial $Q_{\nu^-}Q_\nu$ is even. Consequently writing
$$
         Q_\mu Q_\nu=x^{k+1}-(t_\mu+t_\nu)x^k+
                       \sum_{j<k} c_j x^j,
$$
we have $|c_j|\lesssim1$ for all $j$ and $h|c_j|\lesssim H_2$ for odd $j$. Integrating the displayed product against $\mu-\nu$ gives zero, hence
$$
    h |(t_\mu+t_\nu)D_k|
     \lesssim
      \max_{2\le j\le k+1,\ j\ {\rm even}} |D_j|
         +H_2\max_{1\le j<k,\ j\ {\rm odd}}|D_j|
     \lesssim R_0 .
$$
Indeed the odd indices in that last maximum are at most $k-2$. The zeroth difference vanishes.

Finally multiply (10) by $|D_k|$. Every term on its right is again controlled by $R_0$, using the single even term for $j=k-1$. This proves (9). In particular the potentially tiny norm $h$ cancels without ever dividing an error bound by it in the final estimate.

\newpage

## 17. Completion of the two-error upper bound

Let $\rho$ be the maximum absolute value of an atom of either image. The case $\rho=0$ is trivial. Magnify the positions by $1/\rho$ and put tildes on the resulting quantities. The two combined node lists, one for each comparison, both have diameter at least one after magnification: each contains a point of magnitude one, and zero belongs to the convex hull by centering.

By (7) with $2n$ nodes, allowing shared atoms or omitted zero-weight entries,
$$
      (d/\rho)^{2n-2}\lesssim\widetilde H_i,\qquad i=1,2.
$$
By §§14–16 and the scaling of moments,
$$
 \begin{aligned}
       (d/\rho)^{4n-4}
          &\lesssim \widetilde H_1\widetilde H_2
          \lesssim \widetilde R_0\\
          &\le \rho^{-(4n-4)}R_0
          \lesssim \rho^{-(4n-4)} e .
 \end{aligned}
$$
Here the last step uses (3) only for the original data. We are not assuming observations out to baseline $1/\rho$. This proves the upper bound, including the case of exact pair data.

The role of the common scale is solely to fix the diameter of the node list. It is **not** assumed to be comparable to the smallest gap, the size of any particular cluster, or the distance $d$. This matters for (1): repeated distances and many different small scales are allowed.

By §4 all these estimates hold in the plane. At exact pair agreement and $n=3$, this argument alone would give an eighth power. Section 10 replaces it by the sharp sixth power. We next show why even for three sources one cannot do that for comparable errors in both signals.

\newpage

## 18. A second check by interpolation at the atoms

There is a direct way to confirm the two uses of orthogonality. Suppose $\mu$ has $n$ atoms $x_i$ of weights $w_i>0$. Write $Q=Q_\mu$, $R=Q_{\nu^-}$ and $q_i(x)=Q(x)/(x-x_i)$. These monic polynomials of degree $n-1$ have uniformly bounded coefficients. Put
$$
 h_*=\left(\sum_i\frac1{w_i Q'(x_i)^2}\right)^{-1},\qquad
 P_*(x)=h_*\sum_i\frac{q_i(x)}{w_i Q'(x_i)^2}.
$$
This is a convex combination, so $P_*$ is monic with bounded coefficients. We have $w_iP_*(x_i)=h_*/Q'(x_i)$. Thus integration against $P_*\,d\mu$ on polynomials of degree at most $n-1$ gives $h_*$ times their leading coefficient at degree $n-1$ by Lagrange interpolation. In particular $P_*=P$ and $h_*=h$ as in §15. Taking the test $R-Q$ gives the root sum in (10).

For the coefficient estimate of §16, the identities
$$
     w_i Q'(x_i)R(x_i)=\int q_i R\,d(\mu-\nu^-)
$$
give absolute bounds $O(H_2)$ on the left. Interpolate $R-Q$ on the $x_i$:
$$
   h_*(R-Q)=\sum_i\frac{h_*}{w_i Q'(x_i)^2}
            \left(\int q_i R\,d(\mu-\nu^-)\right)q_i .
$$
The prefactors again sum to one. This checks the cancellation for small gaps and weak components directly. It also works when $\nu$ has fewer atoms by padding its polynomial, although the simpler low-degree argument in §15 suffices there.

\newpage

## 19. A pair that saturates the two-error bound

For $n\ge3$ take a real symmetric tridiagonal matrix $J_\sigma$ with
$$
 \begin{aligned}
 \text{diagonal:}&\quad 0,\ldots,0,c,\sigma-c,\\
 \text{off-diagonal:}&\quad 1,\ldots,1,b,\\
 &\qquad c=3/5,\quad b=4/5,\quad \sigma=\pm1.
 \end{aligned}
$$
Take the spectral measure $\mu_\sigma$ at the first coordinate vector. Thus the positions are the eigenvalues, with weights the squared first components of unit eigenvectors. Each eigenvector is determined by its first component by the three-term recurrence; this gives simple eigenvalues and positive weights. The masses sum to one, the mean is zero and $m_j(\mu_\sigma)=(J_\sigma^j)_{11}$. The support lies in $[-3,3]$ by the row sums in absolute value. Later we contract by $0<h\le1/3$.

Set $q=2n-3$ and $p=2n-1$. A walk from the first site back to itself of odd length must use a nonzero diagonal. The shortest reaches the penultimate site, uses its diagonal once and returns. A difference between the two matrices requires the last diagonal. Consequently
$$
 \begin{aligned}
   m_j(\mu_\sigma)&=0 &&(j<q,\ j\text{ odd}),\\
   m_q(\mu_\sigma)&=c,\\
   m_j(\mu_+)&=m_j(\mu_-) &&(j<p),\\
   m_p(\mu_+)-m_p(\mu_-)&=2b^2 .
 \end{aligned}
$$
Thus the two images are neither equal nor inversions, and their distance after scaling is a fixed positive constant times $h$. The issue is whether even moments, beginning just after $p$, would already distinguish the images in the observable real signals. The endpoint parameters force further cancellations.

\newpage

## 20. Determinant cancellation

Use ordinary moment series $M_\sigma(z)=((I-zJ_\sigma)^{-1})_{11}$ and write $D_\sigma=\det(I-zJ_\sigma)$. The resolvent identity applied to the change of two in the last diagonal gives
$$
                M_+(z)-M_-(z)=
                   \frac{2 b^2 z^{2n-1}}{D_+(z)D_-(z)}.             \tag{11}
$$
Indeed the corner entries of the inverses are $b z^{n-1}/D_\sigma$ by cofactor expansion along the chain.

Put $F_{-1}=0$, $F_0=1$, $F_j=F_{j-1}-z^2 F_{j-2}$ for $j\ge1$. These are the determinants for the initial unmodified chain of $j$ sites, with $F_1=1$. Set $H=F_{n-3}$, $B=F_{n-2}$, $C=F_{n-1}$. The determinant through the penultimate site is $C-czB$, whence, using $b^2+c^2=1$,
$$
 \begin{aligned}
 D_\sigma&=(1-(\sigma-c)z)(C-czB)-b^2z^2 B\\
         &=C-z^2B-cz^3 H-\sigma z(C-czB).
 \end{aligned}
$$
The odd part of $D_+D_-$ is therefore
$$
 \begin{aligned}
  2c z^3\big[(B-H)C+z^2BH\big]
   &=2c z^5(BH-F_{n-4}C)\\
   &=2c z^{2n-1}.
 \end{aligned}
$$
For the last equality $BH-F_{n-4}C$ is one at $n=3$ and multiplies by $z^2$ at each step by the recurrence. Since the denominator of (11) has constant term one, the first **even** moment difference occurs at $4n-2$ and is $-4b^2 c$.

\newpage

## 21. Reading off the observable power

For the two spectral measures contract the positions by $h$. Taylor coefficients of $V_\sigma(t)$ in $h$ are $i^j t^j m_j(\mu_\sigma)/j!$. In $P$ and $\Re B$ only even total degrees survive. Products with no odd factor cannot differ below degree $4n-2$ by §20. Products with odd factors must use at least two. A difference requires a differing factor of degree at least $p$ and another odd term of degree at least $q$ (or a differing even term, already of higher order). Thus both signals agree through degree $p+q-1=4n-5$.

These Taylor bounds are uniform on the data domains: for example the triple-product exponent has magnitude at most $9h$ before taking the exponential, by §19. The pair signal already has a nonzero difference at degree $p+q$: at $t=1$ its coefficient in the difference is
$$
             \frac{2(-1)^{(p+q-2)/2}}{p!q!}
                      c\, (2 b^2).
$$
Indeed the two terms are those with one moment of degree $p$ and one of degree $q$ in the square of the imaginary part. No even-only term can cancel them. We obtain
$$
              e\asymp h^{4n-4},\qquad d\asymp h .
$$
Choosing $h$ a sufficiently small constant times $\epsilon^{1/(4n-4)}$ completes Theorem II, and with §§10–12 proves all the bounds in Theorem I.

In particular the sharp upper bound for $A_n$ alone cannot be used to argue that the power $2n$ in (1) fails. The matrix examples leave a nonzero signature in the pair data as soon as they separate in the observed signals. In contrast the grid construction of §11 keeps those data identical at **every** baseline, even outside the measured band.

\newpage

## 22. Exact tests and possible counterexamples

**triples.py** accepts a rational line example with positive masses. It checks the support, total mass, centering, every grouped difference weight in (5) and the two transport costs from cumulative sums. It finds $p,q$ and compares §12 with direct evaluation of the distribution of $X+Y-2Z$ up to the leading even difference. For $n=3,\ldots,12$ the examples in §11 with $s=2$ gave first triple differences at $6,8,\ldots,24$. The script also rejects a reflected copy, a wrong pair signal and an overstated order.

A disproof by a fixed rational shape would give a file for which the last test in the guide succeeds with requested minimum $2n+1$. No rationality assumption is part of the question. A varying family could instead supply exact identities for (5) and bounds showing $H_1H_2=o(d^{2n})$ as $d$ tends to zero. By §§4 and 7 this would suffice.

**enumerate_pairs.py** checks a finite sample in which both extreme grid sites $0,L$ are occupied, $2\le L\le9$, and each image has three to six sites of positive integer weights from one to four before normalization. Removing common weight factors and reflection gives 328,074 images. Grouping normalized weighted differences gives 441 nontrivial pairs; all have $p+q=6$. This gives no evidence against the tuned higher orders of §11, which the small weight range can miss. It does not check families at vanishing flux ratios.

**walks.py** uses integer walks on $5J_\sigma$ and binomial sums, independently of the determinant identity. For $n=3,\ldots,21$ the first even moment difference was at $4n-2$, and both the pair and equal-leg real triple differences began at $4n-4$. Changing the negative endpoint from $-8$ to $-7$ at $n=7$ brought the first even difference down to degree 14. These checks do not use any floating-point diagonalization.

\newpage

## 23. Sources and scope

**[1]** A. Zmija et al., [*Towards measuring astrophysical third-order correlation functions with the H.E.S.S. optical intensity interferometer*](https://doi.org/10.1093/mnras/staf2184), [preprint](https://arxiv.org/abs/2512.13485v1), Eqs. (4)–(7). Our data model is idealized. The paper distinguishes the stellar observations from its laboratory demonstration of closure information.

**[2]** V. Malvimat, O. Wucknitz and P. Saha, [*Intensity interferometry with more than two detectors?*](https://arxiv.org/abs/1304.3391v2), Eqs. (12)–(14) on normalized three-point correlations.

**[3]** M. Bojer et al., [*Phase retrieval in incoherent diffractive imaging using higher-order photon correlation functions*](https://doi.org/10.1088/1367-2630/ad5227), [preprint](https://arxiv.org/abs/2312.12168v1), Eq. (17) and the discussion of sign ambiguity for discrete closure equations. Here we work with a continuum, positive atomic sources and deterministic norm errors.

**[4]** R. Beinert, [*Non-negativity constraints in the one-dimensional discrete-time phase retrieval problem*](https://arxiv.org/abs/1605.05482v1), Theorem 2.2. Section 10 uses the equivalent reciprocal-polynomial construction.

**[5]** R. Beinert and G. Plonka, [*Sparse phase retrieval of one-dimensional signals by Prony's method*](https://doi.org/10.3389/fams.2017.00005), [preprint](https://arxiv.org/abs/1701.08947v1), Theorem 3.1 and Corollary 3.2.

**[6]** Y. Wu and P. Yang, [*Optimal estimation of Gaussian mixtures via denoised method of moments*](https://doi.org/10.1214/19-AOS1873), [preprint](https://arxiv.org/abs/1807.07237v2), Proposition 1 on atomic moment comparison.

**[7]** P. Liu and H. Ammari, [*Super-resolution of positive near-colliding point sources*](https://doi.org/10.1093/imaiai/iaad048), [preprint](https://arxiv.org/abs/2212.00536v1), Theorem 2.3 on recovery with noisy Fourier data. The observable and loss here are different.

**[8]** N. Dalal, B. Dai and M. K. Browning, [*The information content of optical intensity interferometry*](https://arxiv.org/abs/2609.05602v1), image inference from intensity data using a prior. Our question does not impose a prior or assume a generic source geometry.
