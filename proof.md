# A spherical light barrier around a dark point

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)  
Equal proposers. New question and partial results for review.

## 1. What limits the weakest direction?

Imagine a point particle repelled by light. The field is zero at its initial position. We want every path to a distant exterior to cross a bright region. Require the barrier to work already on one prescribed sphere, and allow illumination from all directions. The laser is monochromatic; amplitudes, including those of different polarizations, add coherently.

There is a natural scale for this experiment. Given an angular spectrum of unit squared norm, the **mean** electric intensity on the sphere has an exact upper bound $U$. Even a single field can attain this mean at large radii. And if one can add intensities of independent fields, a rotational average gives the same value at every point.

Let $B$ be the best **minimum** intensity for one field under the same normalization. For a radius $R$ in inverse wavenumbers, we obtain
$$
 0<1-B(R)/U(R)\le C R^{-2/3}\log R
$$
for all sufficiently large real $R$. The construction uses two orthogonal components of one field. One fills in the dark rings of the other. It costs power to flatten the sum near the poles.

**Can we reach a relative deficit of order at most $R^{-2/3}$?** We show that any such family would have to distribute appreciable power over large azimuthal orders about **every** axis. The general answer is unknown to us.

\newpage

## 2. Model and quantifiers

Write $d\sigma=d\Omega/(4\pi)$ on $S^2$. An admissible complex angular spectrum $a\in L^2(d\sigma;\mathbb C^3)$ satisfies
$$
 s\cdot a(s)=0\quad\text{a.e.},\qquad
 \int a\,d\sigma=0,\qquad \int |a|^2\,d\sigma=1 .
$$
In units with wavenumber one, put
$$
 E_a(x)=\int a(s)e^{i x\cdot s}\,d\sigma(s).
$$
These are regular source-free Maxwell electric fields: each plane wave is transverse, with its magnetic amplitude determined by a cross product and the wave impedance. We use the squared Hermitian norm of the electric phasor, omitting constant physical factors. The budget is on the incident spectrum, not net flux through a closed surface.

For the spherical Bessel functions $j_\ell$ of the first kind define
$$
 \begin{aligned}
 U(R)&=\max_{\ell=0,1,\ldots} j_\ell(R)^2,\\
 D_R(a)&=1-\min_{\omega\in S^2}|E_a(R\omega)|^2/U(R),\\
 B(R)&=\sup_a\min_{\omega\in S^2}|E_a(R\omega)|^2 .
 \end{aligned}
$$
The field may change with $R$. Are there finite $C,R_0>0$ such that
$$
 \boxed{\quad R^{2/3}\inf_a D_R(a)\le C\qquad(R\ge R_0)\ ?\quad}
$$
A negative answer requires radii tending to infinity on which this scaled infimum is unbounded. No limiting constant or particular divergence rate is required. All logarithms below are natural.

\newpage

## 3. Partial results and their scope

For an axis $e$ use its polar coordinates to expand the three **Cartesian** components of $a$ in orthonormal scalar harmonics. Let $a_{\ell m}$ collect the three coefficients, and set
$$
 T_e(a,\rho)=\sum_{\ell,\,|m|>\rho R}|a_{\ell m}|^2 .
$$
The choice of a constant orthonormal frame for the values is immaterial. A moving spherical frame would change the definition.

**Theorem.** For all sufficiently large $R$:

1. The sharp mean bound is $U(R)\asymp R^{-5/3}$, but $B(R)<U(R)$.
2. An admissible field with Cartesian orders $0,\pm1$ has $D_R(a)\le C R^{-2/3}\log R$.
3. For some absolute $c>0$ and sufficiently small fixed $\rho_0>0$, uniformly for every axis,
$$
 \left.
 \begin{array}{c}
 R^{-1/4}\le \rho\le\rho_0\\
 T_e(a,\rho)\le\rho
 \end{array}
 \right\}
 \quad\Longrightarrow\quad
 R^{2/3}D_R(a)\ge c\log(1/\rho).
$$

Thus for any fixed $0<\eta\le1$, the optimal deficit under a cutoff $|m|\le R^{1-\eta}$ about some axis is of order $R^{-2/3}\log R$. Use $\rho=R^{-\min(\eta,1/4)}$. Even a small tail as in part 3 is allowed.

If $R^{2/3}D_R(a)\le K$ uniformly, choose a fixed $\rho$ so small that $c\log(1/\rho)>K$. Eventually $T_e(a,\rho)>\rho$ simultaneously for all $e$. This is a necessary condition, not a construction.

\newpage

## 4. The mean bound and the incoherent benchmark

Use harmonics $Y_{\ell m}$ of norm one with respect to $d\sigma$. Their addition formula has diagonal $2\ell+1$. The plane wave expansion [1] gives
$$
 \int Y_{\ell m}(s)e^{iR\omega\cdot s}\,d\sigma(s)
   =i^\ell j_\ell(R)Y_{\ell m}(\omega).
$$
In particular, $\sum_\ell (2\ell+1)j_\ell(R)^2=1$ by Parseval applied to the plane wave. Thus the maximum defining $U$ exists and is positive. Componentwise diagonalization gives
$$
 \int |E_a(R\omega)|^2\,d\sigma(\omega)
   =\sum_{\ell,m}j_\ell(R)^2|a_{\ell m}|^2\le U(R).
$$

Write $\lambda_\ell=\ell(\ell+1)$, and let $\nabla_S$ denote the spherical gradient. For any maximizing degree $d\ge1$, take
$$
 T_{dm}(s)=s\times\nabla_S Y_{dm}(s)/\sqrt{\lambda_d}.
$$
This spectrum is tangent and has unit norm by integration by parts. Its Cartesian entries have degree $d$, since infinitesimal rotations preserve harmonic degree. In particular the mean is zero, and the output on the sphere is $i^d j_d(R)T_{dm}$. This attains the mean bound. Sections 5–6 ensure such a $d$ exists for all large $R$.

By rotation invariance and integration, $\sum_m|T_{dm}(\omega)|^2=2d+1$. Equal **incoherent** powers in these modes therefore give a constant intensity $U$. Coherent addition introduces cross terms and need not give this pattern.

\newpage

## 5. Which degrees carry the most power?

Put $\nu=\ell+1/2$, $t=(R-\nu)/R^{1/3}$. For any fixed $T$ we have
$$
 R^{1/3}J_\nu(R)=F(t)+O_T(R^{-2/3}),\qquad
 F(t)=2^{1/3}\operatorname{Ai}(-2^{1/3}t),\qquad |t|\le T .
$$
Indeed in the uniform large-order expansion [2], $z=R/\nu=1+O_T(R^{-2/3})$. The smooth turning coordinate has $\zeta=2^{1/3}(1-z)+O((1-z)^2)$, by expansion of its defining integrals. Hence $\nu^{2/3}\zeta=-2^{1/3}t+O_T(R^{-2/3})$, and $(4\zeta/(1-z^2))^{1/4}=2^{1/3}+O_T(R^{-2/3})$. The leading coefficient is one; after rescaling, the term with the Airy derivative is $O_T(\nu^{-4/3})$. The Airy arguments stay bounded.

The square $F^2$ has a unique global maximum at $a_*>0$ where $-2^{1/3}a_*$ is the negative zero of $\operatorname{Ai}'$ closest to zero. Indeed $y(u)=\operatorname{Ai}(-u)$ increases up to that first peak from the decaying positive-argument side [2]. For $u>0$,
$$
 (y^2+y'^2/u)'=-y'^2/u^2 .
$$
It decreases strictly between any two distinct positive arguments, which bounds every value after the first peak. The curvature of $F^2$ there is strictly negative by the Airy equation.

The scale for the discrete maximum is therefore set by
$$
 n=\operatorname{round}(R-a_*R^{1/3}-1/2).
$$
Either rounding convention at a tie will work. We do not assume that $n$ itself maximizes the multiplier.

\newpage

## 6. Excluding remote orders

The real integral in Schläfli's formula [2] has phase $\nu\theta-R\sin\theta$ on $[0,\pi]$ up to sign. The additional integral is bounded in magnitude by $1/R$, since $\sinh v\ge v$. Where the phase derivative is monotone and of magnitude at least $b>0$, one integration by parts bounds the oscillatory integral by $C/b$.

For $\nu>R+TR^{1/3}$ use $b=\nu-R$. For $0<\nu<R-TR^{1/3}$, the stationary point is $\theta_0=\arccos(\nu/R)$, and
$$
 S=\sin\theta_0\ge \sqrt{(R-\nu)/R},
 \qquad w=(RS)^{-1/2}.
$$
For $T$ large, $w/S\le T^{-3/4}$; discard $|\theta-\theta_0|<w$ at cost $2w$. The derivative at either boundary has magnitude at least $c R S w$, by integrating the second derivative there from the stationary point. On both remaining intervals the first derivative estimate costs $O(w)$. Thus outside the transition window
$$
 R^{1/3}|J_\nu(R)|\le C T^{-1/4}+O(R^{-2/3}).
$$

Fix $T$ sufficiently large. The value at $n$ and Section 5 now force all maximizers into any fixed neighborhood of $t=a_*$ for large $R$. Throughout a small such neighborhood $j_\ell=\sqrt{\pi/(2R)}J_\nu(R)>0$ and $\nu<R$. The recurrence [1]
$$
 j_{\ell-1}+j_{\ell+1}=2(\nu/R)j_\ell
$$
makes the sequence strictly concave there. Two distinct maximizing indices can only be adjacent. This argument includes radii at which the maximizing index switches.

\newpage

## 7. Two radial estimates

Here are the precise consequences used below, with all Bessel functions evaluated at $R$. Set $\epsilon=R^{-2/3}$. We have
$$
 U=\frac{\pi}{2}R^{-5/3}\big(F(a_*)^2+O(\epsilon)\big).
$$
There are absolute positive constants $c,C,c_0$ such that for $k=\ell-n$,
$$
 \begin{aligned}
 1-j_\ell^2/U &\ge c\min(1,\epsilon k^2)-C\epsilon
                  &&(\ell\ge0), \qquad\qquad (1)\\
 U/j_\ell^2 &\le 1+C\epsilon(1+k^2)
                  &&(|k|\le c_0 R^{1/3}). \quad (2)
 \end{aligned}
$$
To see this, at the rounded order the Airy argument in the $t$ variable differs from $a_*$ by at most $R^{-1/3}/2$, so the loss in $F^2$ is $O(\epsilon)$. The maximum formula follows by comparison with the continuous maximum using Sections 5–6. In a fixed small neighborhood the loss in $F^2$ is comparable to $(t-a_*)^2$, which lies between $\epsilon(k^2/2-1)$ and $2\epsilon(k^2+1)$. Outside this neighborhood the loss relative to the maximum is bounded below by a positive constant, using compactness and Section 6. This proves (1).

Choose $c_0$ small enough that in the restricted band we stay in that neighborhood with $j_\ell^2/U\ge1/2$. The upper quadratic loss bound gives (2). There also
$$
 R^2/\lambda_\ell=1+O(\epsilon)
$$
because $\ell=R+O(R^{1/3})$. None of these estimates divides by a Bessel function in a remote oscillatory band.

\newpage

## 8. Why exact saturation is impossible

The map from the closed unit ball of tangent, mean-zero spectra to continuous shell fields is compact: weak convergence gives pointwise convergence, and the integral kernel gives equicontinuity for fixed $R$. If $B=U$, a weak subsequential limit attains the floor $U$ and must have unit norm by Section 4. Its intensity is identically $U$ by the mean bound. Only maximizing degrees occur in the input.

There are at most two, of opposite parity if two. Thus each degree separately is tangent, by applying tangency at antipodal points. Every tangent vector of pure Cartesian degree $d\ge1$ has the form $x\times\nabla Y$ on the sphere for some homogeneous harmonic polynomial $Y$ of degree $d$. Here is a dimension proof. On three copies of the harmonic space $\mathcal H_d$, the map $H\mapsto x\cdot H$ lands in
$$
 \mathcal H_{d+1}\oplus r^2\mathcal H_{d-1},\qquad r^2=x\cdot x,
$$
since its second Laplacian vanishes. It is onto: use $\nabla Q$ for $Q\in\mathcal H_{d+1}$ and $xQ-r^2\nabla Q/(2d-1)$ for $Q\in\mathcal H_{d-1}$. The latter is harmonic and gives $d r^2 Q/(2d-1)$. The kernel dimension is $2d+1$, filled by the injective rotation construction above (a rotation invariant harmonic of positive degree is zero).

Take the highest nonzero output degree $d$. Its squared norm has top harmonic of degree $2d$ nonzero: as polynomials on real $x$,
$$
 |x\times\nabla Y|^2=r^2|\nabla Y|^2-d^2 Y\overline Y .
$$
The irreducible quadratic $r^2$ over $\mathbb C$ cannot divide either harmonic factor, by harmonic decomposition. Thus the polynomial is not divisible by $r^2$, exactly the test for a nonzero top part. Lower terms cannot cancel it. This contradicts constant intensity.

\newpage

## 9. Polar oscillations: equator data

For both directions of the estimate use
$$
 Y_{\ell m}(\theta,\phi)=f_{\ell m}(\theta)e^{im\phi},
 \quad s_\theta=\sin\theta,\quad z=\sqrt{s_\theta}\,f_{\ell m}.
$$
Choose real polar factors with the usual associated Legendre sign for $m\ge0$; negative orders can be obtained by conjugation. We use the polar equation in the form
$$
 z''+p_{\ell m}^2 z=0,\qquad
 p_{\ell m}^2=(\ell+1/2)^2-(m^2-1/4)/s_\theta^2 .
$$
Use the positive root where the right side is positive. Let $b=\pi/2$. For $|m|\le\ell/2$ the vector $(z,z'/p_{\ell m})$ at $b$ lies on a coordinate axis and has length
$$
 \frac{2}{\sqrt\pi}+O(\ell^{-1}+m^2/\ell^2).
$$

Indeed for $\ell+|m|$ even, $z'(b)=0$ and with $u,v=(\ell\pm |m|)/2$ the equator value [3] gives
$$
 f_{\ell m}(b)^2=(2\ell+1)4^{-\ell}
   \binom{2u}{u}\binom{2v}{v}.
$$
Stirling's formula, using $u,v\ge\ell/4$, gives $4/\pi$ times $1+O(\ell^{-1}+m^2/\ell^2)$. For odd parity $z(b)=0$, and the derivative recurrence gives
$$
 f'_{\ell m}(b)=
 -\sqrt{(\ell^2-m^2)(2\ell+1)/(2\ell-1)}\, f_{\ell-1,m}(b).
$$
Divide by $p_{\ell m}(b)$ and use the even formula at $\ell-1$ (both factorial indices still comparable to $\ell$). This proves the stated estimate.

\newpage

## 10. Polar oscillations: a moving phase

Write $p=p_{\ell m}$ and $\Phi_{\ell m}(\theta)=\int_b^\theta p(t)\,dt$. Suppose
$$
 Q=\frac{1+m^2}{\ell^2\sin^2\theta}
$$
is smaller than a fixed small constant. Then over the whole interval between $b$ and $\theta$, $p\asymp\ell$ and $p$ is monotone. For $V=(z,z'/p)^{\mathsf T}$ one has
$$
 V'=p\begin{pmatrix}0&1\\-1&0\end{pmatrix}V
       -\begin{pmatrix}0&0\\0&p'/p\end{pmatrix}V.
$$
After removing the first rotation the integrated operator norm of the remaining term is bounded by
$$
 \int_{\min(b,\theta)}^{\max(b,\theta)}|p'/p|\,dt
 =|\log(p(\theta)/p(b))|\le C Q .
$$
The integral equation or Gronwall's inequality bounds the change in the rotated vector by $(e^{CQ}-1)|V(b)|$. Thus for some constant phase $\alpha_{\ell m}$ chosen from multiples of $\pi/2$ by the initial axis and sign,
$$
 V=\frac{2}{\sqrt{\pi}}
 \binom{\cos(\Phi_{\ell m}+\alpha_{\ell m})}
       {-\sin(\Phi_{\ell m}+\alpha_{\ell m})}
   +O(\ell^{-1}+Q). \qquad (3)
$$
A constant frequency approximation to $p$ would incur a phase error of order up to $(1+m^2)/(\ell\sin\theta)$, large in much of our range. Instead, in Section 17 only the **difference** between nearby degrees will be approximated this way, separately for each $m$.

\newpage

## 11. Two complementary components

We turn to the construction. Put $Y_\ell=Y_{\ell0}=\sqrt{2\ell+1}\,P_\ell(\cos\theta)$ and $Z_\ell=\partial_\theta Y_\ell/\sqrt{\lambda_\ell}$, so $Z_\ell e^{i\phi}$ is an order-one harmonic of unit norm. In this section write $Y=Y_n$, $Z=Z_n$, $s=\sin\theta$ and $L=\lambda_n$. From (3) with $m=0$, for $ns\ge C_1$ with $C_1$ large,
$$
 Y^2+Z^2=\frac4{\pi s}\left(1+O((ns)^{-1})\right). \qquad (4)
$$
Indeed the vector $(\sqrt s Y,\sqrt s Z)$ differs from $V$ in the second entry by $O((ns)^{-1})$, since $p_{n0}/\sqrt L=1+O((ns)^{-2})$ and differentiating $\sqrt s$ costs $\cot\theta/(2\sqrt L)$. For either $f=Y$ or $Z$, (3) also gives $|\partial_\theta f|\le C n/\sqrt s$ there, using orders zero and one.

Everywhere $Y^2+Z^2\le Cn$ and $|\partial_\theta f|\le C n^{3/2}$, by the addition formula and its gradient version (sum of squared gradients constant by rotations, equal to $(2n+1)L$ by integration). For $ns\le C_1$ we also have $Y^2+Z^2\ge c n$. To see this, with $x=\cos\theta$ define
$$
 H_n(x)=P_n(x)^2+(1-x^2)P_n'(x)^2/L .
$$
It is even and the Legendre equation gives $H_n'=2x P_n'^2/L$. Compare $(2n+1)H_n$ at $ns=C_1$ by (4) and use monotonicity towards either pole.

\newpage

## 12. A polynomial envelope with slack

Let $K=\lfloor c_0 R^{1/3}\rfloor$ from (2). We construct an even trigonometric polynomial $g(\theta)$ of degree at most $K$. With $s=|\sin\theta|$ and $\delta\asymp K^{-1}$ we need
$$
 s+\frac{c\delta^2}{s+\delta}\ \le\ (4/\pi)g^2\
 \le\ s+\frac{C\delta^2}{s+\delta}. \qquad (5)
$$
Use $M=\lfloor K/4\rfloor+1$, $\delta=A/M$ for a sufficiently large absolute constant $A$. Convolve $q=(\sin^2\theta+\delta^2)^{1/4}$ on the circle with
$$
 J_M(t)=C_M\left(\frac{\sin(Mt/2)}{\sin(t/2)}\right)^8,\qquad
 \int_{-\pi}^{\pi}J_M(t)\,dt=1 .
$$
The kernel is nonnegative of degree $4(M-1)$; on $[-\pi,\pi]$ it is bounded by $CM(1+M|t|)^{-8}$ by the elementary sine bounds, using $|t|\le 1/M$ to lower bound the normalizing integral before rescaling. Set $g=(\sqrt\pi/2) J_M*q$ using $dt$.

For $j=0,1,2$, $|q^{(j)}|\le C(s+\delta)^{1/2-j}$ by differentiation. Along a shift of length at most $|t|$, $s+\delta$ changes by at most a factor $1+|t|/\delta$ in either direction. Taylor expansion and kernel symmetry give
$$
 |J_M*q-q|\le C(s+\delta)^{-3/2}
  \int_{-\pi}^{\pi}J_M(t)t^2(1+|t|/\delta)^{3/2}\,dt
 \le C M^{-2}(s+\delta)^{-3/2}.
$$
Thus squaring incurs error at most $CM^{-2}/(s+\delta)$. Since $q^2-s=\delta^2/(q^2+s)$, choosing $A$ large proves (5).

\newpage

## 13. Uniform floor and mean cost

The same convolution bounds applied to the derivatives give
$$
 |g'|\le C(s+\delta)^{-1/2},\qquad
 |g''|\le C(s+\delta)^{-3/2}.
$$
Evenness and periodicity imply $g'(0)=g'(\pi)=0$. Thus $|\Delta_S g|=|g''+\cot\theta\,g'|\le C\delta^{-3/2}$ also near the poles by the mean value theorem.

Consider the two targets $gY$ and $gZ$ of Sections 11–12. For all large $n$,
$$
 I=g^2(Y^2+Z^2)\ge1\qquad\text{everywhere}.
$$
Indeed for $ns\le C_1$, $I\ge c n\delta$ by the polar lower bound. For $ns\ge C_1$, use (4) with relative error bounded by $C_2/(ns)\le1/2$. In the product
$$
 \left(1+\frac{c\delta^2}{s(s+\delta)}\right)
 \left(1-\frac{C_2}{ns}\right)
$$
half the added term already dominates $C_2/(ns)$ since $n\delta^2\to\infty$. The slack in (5) avoids having to control individual oscillatory errors by their signs.

For the mean, the two caps $ns\le C_1$ contribute $O(\delta/n)$ by the global upper bound of Section 11. On the rest (4)–(5) give
$$
 (I-1)s\le C\left(\frac{\delta^2}{s+\delta}+\frac1{ns}\right).
$$
After integration with $\frac12\,d\theta$ this yields
$$
 \int I\,d\sigma\le1+C\left(\delta^2\log(1/\delta)+\frac{\log n}{n}\right).
 \qquad (6)
$$

\newpage

## 14. Power in neighboring degrees

Write
$$
 gY=\sum_\ell u_\ell Y_\ell,\qquad
 gZ=\sum_\ell v_\ell Z_\ell .
$$
Both are supported on $|\ell-n|\le K$: an even trigonometric polynomial of degree $K$ is a polynomial in $\cos\theta$ of degree at most $K$. Each multiplication by $\cos\theta$ changes degree by one, for order zero and for order one [3]. In the second expansion use $Z_\ell e^{i\phi}$ for this argument and for scalar Parseval. Thus
$$
 \sum_\ell(|u_\ell|^2+|v_\ell|^2)=\int I\,d\sigma .
$$
We claim
$$
 \sum_\ell(\ell-n)^2(|u_\ell|^2+|v_\ell|^2)\le C\log n . \qquad (7)
$$
For either normalized harmonic $f=Y$ or $Z e^{i\phi}$,
$$
 (-\Delta_S-\lambda_n)(gf)=-(\Delta_S g) f-2g'\partial_\theta f .
$$
The first term has squared norm $O(\delta^{-3})$. The second, by the derivative bounds of Sections 11 and 13, has squared norm at most
$$
 C\left(\frac{n^3}{\delta}n^{-2}
    +n^2\int_0^\pi\frac{d\theta}{\sin\theta+\delta}\right)
 \le C n^2\log n ,
$$
where the first term estimates the polar caps. Since $|\lambda_\ell-\lambda_n|\ge n|\ell-n|$, the spectral theorem gives (7). A bound using only the total bandwidth $K$ here would give an order-one power penalty.

\newpage

## 15. Realizing both targets with one spectrum

Use the two mutually orthonormal families
$$
 T_{\ell0}=Z_\ell e_\phi,\qquad
 S_{\ell0}=\nabla_S Y_\ell/\sqrt{\lambda_\ell}=Z_\ell e_\theta .
$$
Orthonormality follows by integration by parts and the pointwise orthogonality of the two directions. Both have only Cartesian orders $0,\pm1$. For $\ell\ge2$ both have zero mean: for $T$ see Section 4, and for $S$ test against any constant $v$, using $\nabla_S(v\cdot s)$ and orthogonality to degree one.

On the observation sphere the $T$ input gives $i^\ell j_\ell Z_\ell e_\phi$ by Section 4. The $S$ input has no azimuthal output by reflection in the observation meridian. For its radial output, integration by parts gives
$$
 \begin{aligned}
 \omega\cdot E_{S_{\ell0}}(R\omega)
 &=\frac{\int\nabla_S Y_\ell\cdot\nabla_S e^{i R\omega\cdot s}\,d\sigma(s)}
       {iR\sqrt{\lambda_\ell}}\\
 &=i^{\ell-1}\sqrt{\lambda_\ell}\,(j_\ell/R)Y_\ell(\omega).
 \end{aligned}
$$
Multiply each $S$ input by $u_\ell$ divided by its radial multiplier, and each $T$ input by $v_\ell$ divided by its azimuthal multiplier. Add these **amplitudes**. Every used degree is at least two for large $R$, and (2) ensures nonzero multipliers. The two prescribed outputs are orthogonal, and any extra meridional output can only increase the intensity. At the poles apply continuity.

The squared norm of this input before normalization is
$$
 P=\sum_\ell\frac{R^2|u_\ell|^2/\lambda_\ell+|v_\ell|^2}{j_\ell^2}
 \le U^{-1}(1+C R^{-2/3}\log R)
$$
by (2), (6), (7) and Section 7. Dividing the field by $\sqrt P$ proves part 2 of the theorem.

\newpage

## 16. A near optimum must be spectrally narrow

We now prove part 3 for an arbitrary spectrum under its tail hypothesis. Write $D=D_R(a)$, $H=1+R^{2/3}D$ and $F_a(\omega)=E_a(R\omega)/\sqrt U$. By Section 4,
$$
 |F_a|^2\ge1-D,\quad \int |F_a|^2\,d\sigma\le1,\quad
 \int \big||F_a|^2-1\big|\,d\sigma\le2D.
$$
We may assume $R^{2/3}D\le\log(1/\rho)$, since otherwise the claim already holds. Thus $H\le1+\log(1/\rho)$.

By (1) and the unit input norm,
$$
 \sum_{\ell,m}\min(1,R^{-2/3}(\ell-n)^2)|a_{\ell m}|^2
    \le C(D+R^{-2/3}).
$$
First truncate to $|\ell-n|\le c_0 R^{1/3}$. The discarded output has norm at most $C R^{-1/3}\sqrt H$ in $L^2$ by the multiplier bound, hence the intensity changes in $L^1$ by at most twice this much. Next discard $|m|>\rho R$. In the **azimuthal average** of intensity this last step simply removes a nonnegative term by orthogonality in $\phi$, of integrated mass at most $\rho$.

Call the retained output $G$. Write $b_{km}\in\mathbb C^3$ for its normalized coefficients at $\ell=n+k$, and $b_k=(b_{km})_m$. We have
$$
 \sum_k(1+k^2)\|b_k\|^2\le C H,\qquad
 \sum_k\|b_k\|\le C\sqrt H .
$$
Here one can decrease $c_0$ to be at most one. No assertion of tangency or darkness is needed for the truncated output.

\newpage

## 17. Aligning nearby degrees for each order

Set $h=\rho^{1/4}$ and work on $h\le\theta\le b=\pi/2$. Here $R^{-1/4}\le\rho$ and $\rho\le\rho_0$ with $\rho_0$ chosen sufficiently small. On the retained band $1+m^2\le C\rho^2 n^2$, so (3) holds uniformly with $Q\le C\rho^2/h^2$.

Extend the degree argument in the square root $p_{\ell m}$ to real $d$ between $n$ and $n+k$. We have
$$
 \left|\partial_d p_{dm}(t)-1\right|
 =\left|\frac{d+1/2}{p_{dm}(t)}-1\right|
 \le C\rho^2/\sin^2 t
$$
for $\theta\le t\le b$. Integration in $t$ and $d$ yields
$$
 |\Phi_{n+k,m}(\theta)-\Phi_{nm}(\theta)-k(\theta-b)|
       \le C |k|\rho^2/h .
$$
Consequently $z_{n+k,m}=\sqrt{\sin\theta}\, f_{n+k,m}$ is approximated by
$$
 \frac{2}{\sqrt\pi}
 \cos(\Phi_{nm}(\theta)+k(\theta-b)+\alpha_{n+k,m})
$$
to within
$$
 C\left(n^{-1}+\rho^2/h^2+\min(1,|k|\rho^2/h)\right). \qquad (8)
$$
The minimum is justified by the bounded range of cosine. It matters because the degree cutoff grows with $R$ even at fixed $\rho$. All phases $\alpha_{n+k,m}$ are constants in $\theta$.

\newpage

## 18. Dimension independent error control

Let $\langle\cdot\rangle_\phi$ denote the average over azimuth. Regard the coefficients at all retained $m$ and all Cartesian components as one vector. The function $\sin\theta\langle|G|^2\rangle_\phi$ is exactly the squared norm of
$$
 W=\left(\sum_k b_{km} z_{n+k,m}\right)_m .
$$
Define the two vector polynomials
$$
 A_{\pm,m}=\frac{1}{\sqrt\pi}
       \sum_k b_{km}\exp\!\left(\pm i[k(\theta-b)+\alpha_{n+k,m}]\right).
$$
Write $A=(A_+,A_-)$ and $V_m=e^{i\Phi_{nm}}A_{+,m}+e^{-i\Phi_{nm}}A_{-,m}$. Parseval and Section 16 give
$$
 \int_0^{2\pi}(\|A\|^2+\|A'\|^2)\,d\theta\le CH,\qquad
 \sup_\theta\|A\|\le C\sqrt H .
$$
By (8), summing in $k$ using the Euclidean norm across orders,
$$
 \|W-V\|\le C\sqrt H
       \left(n^{-1}+\rho^2/h^2+\rho/\sqrt h\right).
$$
Indeed for $0<q=\rho^2/h<1$, split at $|k|=1/q$ to obtain
$$
 \sum_k\frac{\min(1,|k|q)^2}{1+k^2}\le Cq .
$$
Apply Cauchy–Schwarz with the weighted sum in Section 16. Thus the uniform squared norm error is at most $CH(n^{-1}+\rho^2/h^2+\rho/\sqrt h)$. There is no factor for the number of azimuthal orders.

\newpage

## 19. Averaging the two phase directions

On any interval $J\subset[h,b]$,
$$
 \left|\int_J(\|V\|^2-\|A\|^2)\,d\theta\right|\le C H/n .
$$
The difference is twice the real part of a sum of terms $e^{2i\Phi_{nm}} w_m$, with $w_m$ an inner product of $A_{+,m}$ and $A_{-,m}$. For each $m$, $p_{nm}\asymp n$ is monotone. Integrate by parts using $(e^{2i\Phi_{nm}})'=2i p_{nm}e^{2i\Phi_{nm}}$. Boundary terms and the variation of $1/p_{nm}$ cost at most $C\sup|w_m|/n$; the other term costs $C\int_J|w_m'|/n$. Summed over $m$ both bounds have the claimed size by Section 18, the product rule and the one-dimensional $H^1$ bound for the supremum applied **before summation** to each component on $[0,2\pi]$.

Together with Sections 16 and 18, this proves
$$
 \begin{aligned}
 \left|\int_J(\|A\|^2-\sin\theta)\,d\theta\right|
 \le C\big[&D+R^{-1/3}\sqrt H+\rho\\
          &+H(n^{-1}+\rho^2/h^2+\rho/\sqrt h)\big].
 \end{aligned}
$$
The factor $1/2$ from normalized spherical area is absorbed in $C$. The right side is at most $h^2/10$ upon fixing $\rho_0$ sufficiently small and $R$ large. Indeed $R^{-1/3}\le\rho^{4/3}$, $n\asymp R$, $H\le1+\log(1/\rho)$ and the term $\rho/\sqrt h=\rho^{7/8}$ also beats $h^2=\rho^{1/2}$. These are uniform estimates, including for fixed small $\rho$ as $R\to\infty$.

\newpage

## 20. The logarithm from disjoint angular scales

Choose $t\ge h$ with $16t\le1$. By Section 19 the average of $\|A\|^2$ on $[t,2t]$ is at most $1.6t$, using $\sin\theta\le\theta$. On $[8t,16t]$ the average is at least $5t$, using $\sin\theta\ge\theta/2$. Indeed the linear lower bound gives $6t$ before subtracting at most $h^2/(80t)$.

Thus there are two points in $[t,16t]$ whose norms differ by at least $(\sqrt5-\sqrt{1.6})\sqrt t$. Cauchy–Schwarz implies
$$
 \int_t^{16t}\|A'(\theta)\|^2\,d\theta
 \ \ge\ \frac{(\sqrt5-\sqrt{1.6})^2}{15}.
$$
Use $t=h,16h,16^2h,\ldots$ while $16t\le1$. The interiors are disjoint, so Section 18 yields
$$
 C H\ge c\lfloor\log(1/h)/\log 16\rfloor .
$$
Substitute $h=\rho^{1/4}$ and decrease $\rho_0$ if necessary to absorb rounding and the additive one in $H$. This proves part 3.

**Limitation.** The estimate assumes concentration near low orders about one axis. Without it, $p_{\ell m}$ can vanish or become imaginary within the intervals used. It is not legitimate to apply the argument to each rotated component separately: the near-constant intensity belongs to the whole coherent field. Even the sharp mean bound alone puts no restriction on $m$ within a maximizing degree.

\newpage

## 21. Finite radii: checkable examples

For a finite example replace $Y,Z$ in the targets by $P_n(x),-\sqrt{1-x^2}P_n'(x)/\sqrt{\lambda_n}$, where $x=\cos\theta$. The common scaling cancels. Use an envelope
$$
 g=q_0+q_1\cos(2\theta)+q_2\cos(4\theta)
$$
with the integer coefficients in cases.json. Expand by exact polynomial elimination
$$
 gP_n=\sum_\ell u_\ell P_\ell,\qquad
 gP_n'=\sum_\ell v_\ell P_\ell',
$$
where $g$ is viewed as a polynomial in $x$ and only $\ell=n-4,n-2,\dots,n+4$ occur (step two). Section 15 in this convention gives input cost
$$
 P=\sum_\ell\frac{u_\ell^2 R^2/\lambda_\ell+v_\ell^2\lambda_\ell/\lambda_n}
                     {(2\ell+1)j_\ell(R)^2}.
$$
The program shells.py uses real balls for the radial factors, comparing all $\ell<R+45$ to degree $n$ and bounding every remaining square by the leftover Parseval mass divided by $2(R+45)+1$.

On $0\le x\le1$, $q_1<-4|q_2|$ and $q_0+q_1+q_2>0$ imply $g$ is decreasing and positive. On every subinterval $[a,b]$ the normalized intensity relative to $U$ is at least
$$
 H_n(a)g(b)^2/(P U)
$$
by Section 11. Evenness handles negative $x$. The program bisects until all lower bounds clear the requested floor, or rejects if a test fails or the depth limit is reached. This proves a sufficient floor, without estimating the smallest omitted meridional contribution.

\newpage

## 22. Checks against direct integration

The certificates give the following lower bounds, with the number of accepted intervals on $[0,1]$:
$$
 \begin{array}{rrrr}
 R&n&B(R)/U(R)\ \text{at least}&\text{intervals}\\
 32&29&0.8118&196\\
 96&92&0.8820&173\\
 192&187&0.9045&189
 \end{array}
$$

\includegraphics[width=\linewidth]{shells.png}

The green curve adds the radial and azimuthal intensities only. Left: polar excess over the unit mean benchmark is possible locally. Right: near the equator the oscillations nearly cancel. The dashed lines are the certified floors. The plot itself is sampled.

As a separate check, audit.py finds coefficients by quadrature and integrates the vector plane waves directly, doing the azimuth integral with $J_0$ and $iJ_1$. On sampled meridians, radial and azimuthal errors were below $3\times10^{-11}$ for targets scaled by $10^{-7}$ relative to Section 21. The sampled full intensities relative to $U$ had minima about $0.81213$, $0.88215$, $0.90466$ after power normalization. These numbers do not enter the proofs.

A second diagnostic, phase.py, checks polar data and phases against the normalized degree recurrence for 450 parameter choices. The analytic estimates in Sections 9–10 and 17 are uniform by proof, not by extrapolation.

\newpage

## 23. Physical interpretation and related work

In the ideal scalar light shift of a far blue-detuned point particle, the potential relative to the dark center is a positive constant times the electric intensity. A continuous escape path to the outside must meet the prescribed sphere, so its maximum potential is at least that constant times the shell minimum. We impose no nondegenerate central Hessian. There may be other zeros inside, and an actual escape saddle can be higher. Finite apertures, scattering forces, finite particle extent and averaging over frequency are outside the model.

**Nearby questions.** These works motivate comparisons; we did not find the question of Section 2 stated or settled in them.

- Y. Xiao et al., [Efficient generation of optical bottle beams](https://arxiv.org/abs/2105.07355), pp. 1–2. The escape intensity compares maxima taken separately along directions. Requiring the same radius in every direction is stronger for a given field.
- D. Barredo et al., [Three-dimensional trapping of individual Rydberg atoms in ponderomotive bottle beam traps](https://arxiv.org/abs/1908.00853v1), Eq. (1). A spatial convolution enters the Rydberg potential. The point-particle model here does not account for it.
- M. Zlabek et al., [Physical Bounds on Optical Micromanipulation: Maximal Stiffness in the Dipole Regime](https://arxiv.org/abs/2606.09554v1), Sections 4–5. Local forces and stiffness probe a different part of the multipole expansion from the large shell.
- F. Dai and J. Ran, [Uniformly bounded real orthonormal bases of spherical harmonics and spherical polynomials](https://arxiv.org/abs/2612.12442v1). Their bound on the supremum norm for a two-degree space on $S^2$ does not provide an almost unit pointwise floor under transverse coherent synthesis.

\newpage

## 24. Formula references and answer criteria

Numbered formula references are to the NIST Digital Library of Mathematical Functions. Our spherical harmonics have the extra factor $\sqrt{4\pi}$ relative to unit norm for ordinary surface area.

[1] Spherical Bessel [definition](https://dlmf.nist.gov/10.47.E3), [plane wave expansion](https://dlmf.nist.gov/10.60.E7), [recurrence](https://dlmf.nist.gov/10.51.E1) and spherical harmonic [addition theorem](https://dlmf.nist.gov/14.30.E9).

[2] [Schläfli integral](https://dlmf.nist.gov/10.9.E6); [uniform large-order expansion](https://dlmf.nist.gov/10.20) (10.20.2–4 and leading coefficient); Airy [equation and initial values](https://dlmf.nist.gov/9.2), [decay](https://dlmf.nist.gov/9.7) and [zeros](https://dlmf.nist.gov/9.9).

[3] [Harmonic normalization](https://dlmf.nist.gov/14.30.E1), [Ferrers values at zero](https://dlmf.nist.gov/14.5.E1), [degree and derivative recurrences](https://dlmf.nist.gov/14.10) (14.10.3 and 14.10.5).

**What would settle the question?**

A positive answer needs an existence proof at every sufficiently large radius, including transitions between radial maximizers. A constructive proof could give spectra together with uniform bounds on their norms, residuals and minimum intensities. A proof need not yield a practical optical device.

A negative answer must bound every admissible coherent spectrum along suitable radii. Pure-degree rigidity alone has no adequate quantitative rate, and the concentration hypothesis of Section 3 is not a consequence of the mean estimate. Neither a finite set of validated radii nor the performance of one family would decide the question.

The estimates and examples here are submitted for review as partial results, independent of any conjecture about the sign of the final answer.
