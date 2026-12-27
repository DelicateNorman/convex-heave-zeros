# Two silent heave frequencies for a convex section?

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST). Equal proposers. Supporting analysis for review, 27 December 2026.

## 1. The design question

In two-dimensional linear water-wave theory take infinite depth, gravity $g>0$, no capillarity or viscosity, and a surface-piercing cylinder in prescribed harmonic vertical motion. Measure depth $y$ downwards and horizontal position by $x$. Normalize the velocity amplitude to one. Put $k=\omega^2/g>0$ for angular frequency $\omega$.

The immersed cross section is
$$
 B_f=\{(x,y):0\le y\le h,\ |x|\le f(y)\}.
$$
Here $h>0$, $f$ is continuous and concave, positive on $[0,h)$, $f(h)=0$, and $f'(0+)$ is finite. Assume $f$ absolutely continuous with $f'\in L^p(0,h)$ for some $p>1$. The class allows a rounded or pointed keel, corners and a part wider than the waterline. It excludes a neck followed by a second outward bulge.

In the water $\Omega=\{y>0\}\setminus B_f$ seek an even-in-$x$ potential $u$ satisfying
$$
      \Delta u=0,\qquad -u_y=ku\text{ on }F,\qquad
                  \partial_n u=n_y\text{ on }S ,
$$
where $F=\{y=0,\ |x|>f(0)\}$, $S$ is the wetted contour and $n$ points out of the water. A silent wavenumber admits a finite-energy solution as specified next.

**Can one such convex section have two distinct silent wavenumbers?**

\newpage

## 2. What counts as silence

Use the real space $\mathcal V$ of functions locally $H^1$ up to the boundary with
$$
             \int_\Omega|\nabla u|^2+\int_F |u|^2<\infty .
$$
Use the weak equation for all $v\in\mathcal V$,
$$
           \int_\Omega\nabla u\cdot\nabla v-k\int_F uv
                         =\int_S n_y v .
$$
By symmetry we can work on the right half, keeping the same formula with all three sets restricted to $x>0$. The artificial boundary below the keel has homogeneous Neumann condition. Even reflection gives a full solution by decomposing tests into even and odd parts. The right-hand side is nonzero since the width must reach zero. A complex solution for this real forcing would give a real one.

The condition excludes progressive waves of constant amplitude at infinity. We pose a **forced** radiation question. The potential is normalized by the prescribed body velocity, not determined together with that velocity by a force-balance equation. A freely oscillating body would need an additional resonance condition. Small damping, a minimum of the radiated power or a zero in a diffraction approximation do not suffice.

The nearest design motivation we found is Yamashita's study [Y] of two wave-free frequencies, with sections constricted between the surface and a bulbous part. The calculations and experiments there do not give two exact zeros for a convex section. Our proofs give a single exact convex example, restrictions on possible pairs, and a construction without convexity. The arbitrary-width convex question remains open here.

\newpage

## 3. One exact zero is possible

For any prescribed $a,k>0$ let $z=x+iy$ and
$$
       G(z)=\frac{a^2}{z}+\frac{i a^2}{kz^2},\qquad
       \psi=\Re G,\quad u=\Im G .
$$
Then $\psi_x=u_y$, $\psi_y=-u_x$ and $-u_y=ku$ on the real line away from zero. The condition $\psi=x$ on the hull gives the prescribed velocity: differentiation along $x=f(y)$ yields $-u_x+f' u_y=f'$. Off the axis, $\psi=x$ reduces to
$$
      (x^2+y^2)^2=a^2(x^2+y^2)+2a^2y/k .
$$
Set
$$
         f(y)=\sqrt{P(y)},\qquad
         P(y)=\tfrac12(a^2+\sqrt{a^4+8a^2 y/k})-y^2
$$
up to the first positive root $h$ of $P$. Here $P(0)=a^2$, $P'(0)=2/k$,
$$
          P''=-2-\frac{8a^4}{k^2(a^4+8a^2 y/k)^{3/2}}<0 .
$$
Thus $h$ is unique and simple. The profile is strictly concave before the keel and $f'(0)=1/(ka)>0$. At $h$ its derivative is in every $L^p$ with $1\le p<2$. The section meets §1 and the pole at the origin is shielded from the water. The field is smooth up to the wetted contour and has the required symmetry and decay. Section 4 checks the global weak formulation.

\newpage

## 4. Energy at infinity and a check by quadrature

For the example $u=O(|z|^{-1})$ and $|\nabla u|=O(|z|^{-2})$. Moreover $u(x,0)=a^2/(kx^2)$. The equation holds for compactly supported tests by integration by parts. It extends to the tests of §2: on a half-annulus $R<|z|<2R$ a trace Poincaré estimate after scaling gives
$$
      \|v\|_{L^2}\le C(R\|\nabla v\|_{L^2}+
                                \sqrt R\|v\|_{L^2(F)})
$$
with the trace taken on its straight edges. This estimate follows on the unit half-annulus by compactness and exclusion of nonzero constants with zero trace there. Cut $v$ off radially between $R$ and $2R$. The displayed inequality and finiteness of energy show convergence in the norm of §2. The same cutoff observation holds for the half-domain using its positive free edge.

For an independent check write $z=R(\theta)e^{i\theta}$ on the hull, $0\le\theta\le\pi$. Then $R^3-a^2 R=2a^2\sin\theta/k$, $R\ge a$. Radial integration gives
$$
 \int_\Omega|\nabla u|^2
  =a^4\int_0^\pi\left(\frac{1}{2R^2}
      +\frac{4\sin\theta}{3kR^3}+\frac{1}{k^2R^4}\right)d\theta .
$$
The free term is $k\int_F u^2=2a/(3k)$. In the hull integral $n_y ds=d(R\cos\theta)$ with increasing $\theta$. These signs give the energy check in **energy.py**. Neither this example nor the numerical check excludes another frequency with a different type of field.

\newpage

## 5. A restriction on finite multipole searches

A pair is impossible if **both** fields have the representation $\psi+i u=G(z)$ with $G$ a finite sum of powers $z^{-j}$, $j\ge1$. This includes §3 but does not assume the same highest order in the two sums.

Indeed the stream function vanishing at infinity is odd in $x$ by symmetry of $u$. Its tangential derivative on the contour equals that of $x$, so $\psi=x$ there by continuity and symmetry. For $R(z)=z-G(z)$ this says
$$
         R(z)=R(-\bar z)\quad\text{on the contour},
$$
because $\Re R=0$ there and $R(-\bar z)=-\overline{R(z)}$. The latter relation is an identity for the rational functions by reflection from the fluid domain. Each $G$ has a pole at zero, since the zero potential cannot meet the body forcing.

Suppose now there are two such functions $G_j$, with pole orders $N_j\ge1$. For $z\ne0$ form the polynomials in $t$
$$
             P_j(z,t)=t^{N_j}\frac{R_j(t)-R_j(z)}{t-z}.
$$
They are monic of degree $N_j$ and have nonzero constant coefficient. Their coefficients are rational functions of $z$. Their resultant in $t$ vanishes for infinitely many $z$, since $t=-\bar z$ is a common root along the contour off the imaginary axis. The resultant therefore vanishes identically.

\newpage

## 6. Why the two multipoles would coincide

For arbitrarily large positive $z$ choose a common root $t$. It cannot be zero. It is not $z$ since both $R_j'$ tend to one at infinity. Consequently $R_j(t)=R_j(z)$ for both indices.

A rational function $R_j(z)=z+O(1/z)$ is one-to-one near infinity on the sphere since it has a simple pole there. Thus $t$ cannot also be in that neighborhood. Since $R_j(z)$ tends to infinity, the selected $t$ must approach the only finite pole, zero. Subtracting the two equations gives
$$
                  G_1(t)-G_2(t)=G_1(z)-G_2(z)\longrightarrow0 .
$$
A nonzero finite sum of negative powers would diverge in modulus along this sequence. Therefore $G_1=G_2$. Different $k$ on the free surface now force $u=0$ there, and hence $\psi_x=0$ as well. Both components vanish on a free ray by decay. The rational function is identically zero, a contradiction.

This exclusion does not rely on concavity. But allowing other poles, infinite expansions, or fields not meromorphic across the hull invalidates parts of this argument. In particular a common shape does not justify assuming two fields belong to this ansatz. We next give results without such a representation.

\newpage

## 7. A vertical moment

Choose $B\ge\max f$ and work on the right half. Following the vertical integral method in [M, Lemma 5.5], define for $x>B$
$$
 m_k[v](x)=\int_0^\infty e^{-ky}v(x,y)\,dy
   =\frac1k\left(v(x,0)+\int_0^\infty e^{-ky}v_y(x,y)\,dy\right).
$$
The identity follows by vertical integration and Cauchy–Schwarz for a.e. $x$. It gives $m_k[v]\in L^2(B,\infty)$. Its derivative is the same vertical integral of $v_x$, also in $L^2$, by testing against horizontal derivatives or first truncating the vertical integrals. Thus the moment has a trace at $B$.

For a solution $u$, testing with $e^{-ky}q(x)$ for $q$ compactly supported in $(B,\infty)$ gives
$$
                \int_B^\infty(m_k[u]'q'-k^2m_k[u]q)=0 .
$$
The only square-integrable solution of the resulting ordinary equation is zero. In particular
$$
   k\int_B^\infty |u(x,0)|^2dx
        \le \tfrac12\int_{x>B,\ y>0}|u_y|^2 .
$$
This last estimate holds for any $u$ with vanishing moment, whether or not it satisfies the field equations. It is useful because the body forcing need not be zero. The portion of the free ray between the waterline and $B$ is not included.

\newpage

## 8. Stream functions for arbitrary silent fields

On the full simply connected domain choose a harmonic conjugate $\psi$ with $\psi_x=u_y,\ \psi_y=-u_x$, normalized to be odd in $x$. Its gradient is square integrable. It is locally $H^1$ up to the boundary by the local Poincaré inequality with its mean fixed on an interior ball. The wetted contour is locally Lipschitz in suitable coordinates; the concave profile gives a convex solid and the finite waterline slope gives a nonzero fluid angle.

On the wetted boundary $\psi=x$ in trace. Indeed the tangential derivative of its trace is the normal flux of $u$ with the orientation used in §3. This holds weakly by integration by parts against smooth boundary tests. The difference is constant on the connected arc, hence zero by oddness. On the free rays $\psi_x=-ku$ in trace, so the trace is locally $H^1$ there, including up to a finite endpoint since $u|_F\in L^2$. The limiting free and body values agree at the endpoints: a jump violates the local $H^{1/2}$ trace condition. Thus $\psi$ extends continuously to finite boundary points by the local Dirichlet boundary regularity of harmonic functions with continuous data on Lipschitz domains. Equivalently, localize by a small circle, using its continuous trace for a.e. radius, and use the exterior cone barrier at the boundary point.

Away from the contacts ordinary smooth boundary regularity on the straight free rays gives
$$
                  \psi_{xx}=k\psi_y\qquad(y=0).
$$
Also $\int_0^\infty e^{-ky}\psi_y\,dy=-m_k[u]'=0$ for $x>B$. Therefore
$$
                    \psi(x,0)=k\int_0^\infty e^{-ky}\psi(x,y)\,dy.
$$
Initially this is an almost-everywhere identity. We justify its endpoint use next.

\newpage

## 9. Decay of the stream function

In the exterior of a large half-disk let $w=\psi_y+k\psi$. Then $w$ is harmonic and $w_y=0$ on the straight edges by §8. It extends evenly across them as a harmonic function in the exterior of a full disk. It is odd in $x$.

On each large half-annulus of radii $R,2R$, oddness gives $\|\psi\|_2\le CR\|\nabla\psi\|_2$ by the mean-zero Poincaré inequality. Hence the reflected $w$ has $L^2$ norm $o(R)$ on the full annulus. Interior estimates give $w=o(1)$ at infinity. Inversion and removability of a bounded harmonic singularity in two dimensions give $w=O(1/|z|)$ and $\nabla w=O(1/|z|^2)$.

Put $s(x)=\psi(x,0)$ on the right free ray. It satisfies
$$
                 s''+k^2s=k w(x,0).
$$
A particular solution tending to zero with its derivative is
$$
                  \int_x^\infty \sin(k(t-x))w(t,0)\,dt .
$$
Indeed integration by parts using the bounds on $w,w_x$ gives convergence and decay for both the sine and cosine integrals. Since $s'\in L^2$, no nonzero homogeneous oscillation can remain. Thus $s(x)\to0$.

Solving $\psi_y+k\psi=w$ upwards in the depth coordinate from $y=0$ for large $|x|$, and from a fixed large depth for bounded $|x|$, gives uniform decay of $\psi$ at infinity. For bounded $|x|$ split the convolution at half the final depth to see this. Thus §8's weighted mean identity extends to $x=B$ by continuity and dominated convergence, even when part of that column is on the contour.

\newpage

## 10. No outward bulge, no silence

Suppose $f(y)\le a=f(0)$ for the entire draft. Then take $B=a$ in §7. The continuous stream function has a positive maximum on the closed right half-domain, since it equals $a$ at the waterline and vanishes on the symmetry axis and at infinity. It cannot attain its maximum at an interior point by the strong maximum principle.

It cannot attain that maximum on the free ray even including $x=a$: §8 represents the value as a normalized positive average of values below, strictly less than the maximum since at large depth they tend to zero. The vertical column at $x=a$ belongs to the closure of the fluid, even if the body has vertical sides.

The maximum must therefore occur on the wetted arc. But there $\psi=x\le a$, and $a$ is already attained at the excluded waterline. This is a contradiction.

In particular a candidate convex profile must have $f'(0+)>0$. The vertical integral comes from a fixed-obstacle uniqueness method; the stream boundary values used here reflect the different, forced problem. The argument does not apply at the waterline of an outward bulge, since the column immediately below it can pass through the solid.

For the rest of the note we study families with half-width $\epsilon f$ and fixed draft. The aim is to compare **nearby distinct** frequencies as well as widely separated ones.

\newpage

## 11. Thin-section results

Take a fixed profile as in §1, with $f'(0+)>0$. For the hull with half-width $\epsilon f$ there is a constant $c_f>0$ such that, for all sufficiently small $\epsilon>0$, there is exactly **one** silent wavenumber in
$$
                          0<k\le c_f\epsilon^{-1/3}.
$$
It tends to the unique positive zero of
$$
                   I_f(k)=\int_0^h e^{-ky} f'(y)\,dy .
$$
The estimate does not exclude a second zero escaping at large wavenumber. The exponent is a sufficient range, not asserted optimal. For $f'(0+)\le0$ there are no zeros at all by §10.

For contrast, without concavity, any prescribed finite set of distinct positive wavenumbers can be realized simultaneously by one sufficiently thin section with a positive piecewise linear profile. The proof adjusts the shape at nonzero width. The roots of the leading integral by themselves would not imply this exact assertion.

We work on the right half. For the intermediate estimates it suffices to assume the profile positive up to the keel, absolutely continuous, with a uniform upper bound for $f'$ and a bound on $\|f'\|_{L^p}$ for some $p>1$. We allow the finite families of Lipschitz profiles used in the construction as well as the concave ones in the question. Extend $f$ by zero below the keel (at $y>h$). Set $B=\epsilon M$ where $M>\max f$ is fixed. The entire strip $x>B$ is then water.

\newpage

## 12. Trace control independent of thinness

On the right half-domain $x>\epsilon f(y),\ y>0$ write
$$
 E_k(v)^2=\int|\nabla v|^2+k\int_{F_+}|v|^2,\qquad
                 D_k=1+k^{-1/2}.
$$
Here $F_+$ is its free ray. On a fixed bounded part of the boundary containing the wetted arc and the free interval up to $B$, for every finite $q\ge2$,
$$
                \|v\|_{L^q(ds)}\le C_q D_k E_k(v).
$$
We explain why even a rounded keel poses no uniformity issue.

Use rotated coordinates $s=y-x$, $r=x+y$. The boundary is one graph $r=G(s)$: first $G=-s$ on the free edge, then $s=y-\epsilon f(y)$, $G=y+\epsilon f(y)$, finally $G=s$ on the axis. Since $\epsilon f'\le1/2$ a.e. for small $\epsilon$, $s$ increases along the side with $ds/dy\ge1/2$ and $-1\le G'\le3$. The domain is above this graph. This includes all sides of the piecewise linear examples.

On a fixed rectangle in $(s,r-G(s))$ above the graph, large enough to include the specified boundary part and the free segment $1<x<2$, the map back has uniformly bounded Lipschitz constants in both directions. Control the $H^1$ norm by the gradient and the trace on that fixed free segment (Poincaré with a boundary term, or compactness modulo constants). The two-dimensional trace theorem and one-dimensional $H^{1/2}$ embedding into each finite $L^q$ prove the estimate. The same local control on exhausting rectangles proves completeness of the energy space for each $k>0$.

\newpage

## 13. A coercive restriction

Write
$$
 b_k(u,v)=\int \nabla u\cdot\nabla v-k\int_{F_+}uv,\qquad
      \ell(v)=\epsilon\int_0^h f'(y)v(\epsilon f(y),y)\,dy .
$$
The latter is the heave forcing, with $n_y ds=\epsilon f'(y)\,dy$ in increasing depth. By Hölder and §12 with $q\ge\max(2,p/(p-1))$,
$$
                         |\ell(v)|\le C\epsilon D_k E_k(v).
$$
The arclength element dominates $dy$.

Restrict to the closed subspace $\mathcal X_k=\{v:m_k[v]=0\text{ on }(B,\infty)\}$. By §7, $k\int_{x>B}|v(x,0)|^2\le\frac12\int|\nabla v|^2$ on this subspace. On the remaining free interval $J=(\epsilon f(0),B)$, §12 with $q=4$ gives
$$
              k\int_J |v(x,0)|^2\le C(1+k)\sqrt\epsilon E_k(v)^2.
$$
Indeed the interval length is $O(\epsilon)$. It follows by addition that
$$
            b_k(v,v)\ge c E_k(v)^2\qquad(v\in\mathcal X_k)
$$
uniformly for $0<k\le\epsilon^{-1/3}$ when $\epsilon$ is sufficiently small. For example, $E_k^2\le(3/2)\|\nabla v\|_2^2+o(1) E_k^2$, while $b_k=2\|\nabla v\|_2^2-E_k^2$ on the diagonal.

\newpage

## 14. Exactly one scalar is missing

By the Hilbert space coercivity theorem there is a unique $u_k\in\mathcal X_k$ with $b_k(u_k,v)=\ell(v)$ for all $v\in\mathcal X_k$, and
$$
                       E_k(u_k)\le C\epsilon D_k .
$$
Any silent field must equal this one by §7. To recover the remaining tests set
$$
 P_k v=e^{-ky}
 \begin{cases}
          p_v(x),&x>B,\\
          p_v(B),&x\le B,
 \end{cases}
 \qquad p_v=2k m_k[v].
$$
Here $p_v\in H^1(B,\infty)$; the matching traces at $B$ give an energy function and $P_k$ is a projection with kernel $\mathcal X_k$. The factor $2k$ normalizes $\int_0^\infty e^{-2ky}dy$.

On $x>B$ the contribution to $b_k(u_k,P_k v)$ is zero. Its horizontal part pairs $m_k[u_k]'$ with $p_v'$, and its vertical part cancels the free boundary term by §7. On the rest $P_k v$ is a scalar times $e^{-ky}$. Since $p_v(B)$ can be arbitrary (extend a smooth compactly supported horizontal profile as above), the full equation holds exactly when
$$
 \begin{aligned}
 0=\mathcal R_\epsilon(k)&=\epsilon I_f(k)-A_k(u_k),\\
 A_k(u)&=\int_{\Omega_+\cap\{x<B\}}\nabla u\cdot\nabla e^{-ky}
                           -k\int_J u(x,0)\,dx .
 \end{aligned}
$$
This is an exact condition for the original linear problem in the coercive range. No outgoing-wave truncation or replacement of the fluid forcing has been made.

\newpage

## 15. Size of the correction

Uniformly in the range of §13, the $L^2$ norm of the gradient of $e^{-ky}$ in the part with $x<B$ is at most $(Bk/2)^{1/2}$ by inclusion in a strip. Also the $L^1$ trace on $J$ costs at most $C\epsilon^{3/4}D_k E_k(u)$ by §12. Consequently
$$
     |A_k(u_k)|/\epsilon
           \le C\left[\sqrt{\epsilon k}\,D_k+
                          k\epsilon^{3/4}D_k^2\right] .
$$
For $0<k\le1$ this is at most $C\sqrt\epsilon$, with no fixed lower cutoff on $k$. For $1\le k\le\epsilon^{-1/3}$ it is at most
$$
                  C(\sqrt{\epsilon k}+k\epsilon^{3/4}).
$$

For a compact interval $K\subset(0,\infty)$ the same argument gives $\|A_k\|\le C_K\sqrt\epsilon$ in the dual of the fixed norm $E_1$. Also
$$
                 \|A_k-A_j\|\le C_K\sqrt\epsilon\,|k-j|
                        \qquad(k,j\in K).
$$
Indeed differentiation of the vertical exponential and its gradient introduces at most a linear factor in $y$ times a uniformly decaying exponential, and the boundary term is linear in $k$.

Controlling just the size of the correction would locate all zeros in a fixed band near zeros of $I_f$. It would not prevent two exact zeros close to a simple zero of $I_f$. We need a corresponding difference estimate for the projected fields.

\newpage

## 16. The subspace moves with frequency

On $K$ the norms $E_k$ are uniformly equivalent to $E_1$. In its operator norm,
$$
        \|P_k\|\le C_K,\qquad \|P_k-P_j\|\le C_K |k-j|.
$$
In fact §7 gives the moment bound into $H^1(B,\infty)$ including its horizontal derivative. The same bound for its $k$ derivative follows using $y e^{-ky}$ in $L^2$ and differentiating the $1/k$ factor in §7. The trace at $B$ is uniformly bounded by the half-line $H^1$ norm. The extension in §14 and its derivative in $k$ have uniform bounds from the same exponential estimates and $B=O(\epsilon)$.

To compare $u_k$ with $u_j$, project the latter to $\widetilde u=(1-P_k)u_j\in\mathcal X_k$. Then
$$
                  E_1(\widetilde u-u_j)\le C_K\epsilon |k-j|
$$
because $P_j u_j=0$. Likewise for $v\in\mathcal X_k$ set $w=(1-P_j)v\in\mathcal X_j$; then $E_1(w-v)\le C_K|k-j|E_1(v)$. Now
$$
 b_k(u_k-\widetilde u,v)=\ell(v-w)+ b_j(u_j,w)-b_k(\widetilde u,v).
$$
The right side is bounded by $C_K\epsilon |k-j|E_1(v)$ by the two projection estimates, the forcing and field bounds, and $\|b_k-b_j\|\le |k-j|$ for $E_1$. Testing with the difference and using coercivity gives
$$
                       E_1(u_k-u_j)\le C_K\epsilon |k-j| .
$$

\newpage

## 17. One crossing for a concave thin section

Together §§15–16 give, on each fixed compact positive interval,
$$
 \left\|\epsilon^{-1}\mathcal R_\epsilon-I_f\right\|_\infty
       +\operatorname{Lip}\left(\epsilon^{-1}\mathcal R_\epsilon-I_f\right)
              \le C_K\sqrt\epsilon .
$$
For concave $f$ with $f'(0+)>0$ choose $y_*$ separating the positive and negative parts of the nonincreasing derivative. Both parts are nontrivial. Then
$$
 \frac{d}{dk}\big[e^{ky_*}I_f(k)\big]
          =\int_0^h(y_*-y)e^{k(y_*-y)} f'(y)\,dy>0 .
$$
Also $I_f(0)=-f(0)<0$ and $k I_f(k)\to f'(0+)>0$ by localization of the exponential. For the latter limit one can split near zero, using boundedness and the one-sided limit of $f'$ there, and exponential decay times the $L^1$ norm on the rest.

Thus $I_f$ has a unique positive root $k_0$, with strictly positive derivative. On a small closed neighborhood its secants have a strictly positive lower bound. The uniform and Lipschitz estimates force a unique crossing of the exact residual there, at $k_0+O(\sqrt\epsilon)$. Any other fixed compact positive interval disjoint from that neighborhood is free of roots for sufficiently small width.

Since $I_f$ is strictly negative close to zero, the uniform estimate of §15 for $0<k\le1$ rules out roots escaping to zero as well. We finish the increasing-band assertion next.

\newpage

## 18. How far could a second zero escape?

For $k$ above a sufficiently large fixed $K_0>1$ we have $k I_f(k)\ge f'(0+)/2$. By §15,
$$
 \frac{k|A_k(u_k)|}{\epsilon}\le
          C(\epsilon^{1/2} k^{3/2}+\epsilon^{3/4} k^2).
$$
For $k\le c_f\epsilon^{-1/3}$, $0<c_f\le1$, the right side is at most
$$
                     C(c_f^{3/2}+c_f^2\epsilon^{1/12}).
$$
Choose $c_f$ sufficiently small and then $\epsilon$ sufficiently small. This excludes all zeros from $K_0$ up to $c_f\epsilon^{-1/3}$, proving §11's first assertion. The constants can depend on the unscaled shape; the statement does not concern all sequences of varying profiles.

As a simple illustration take depth two and slopes $1/4,-1$ on successive unit intervals, with terminal width zero. The nodal half-widths are $3/4,1,0$. Here
$$
                 I_f(k)=\frac{1-e^{-k}}{k}(1/4-e^{-k}).
$$
The unique bounded-band silent wavenumber tends to $\log4$; it is not asserted to equal $\log4$ at positive width.

In general concavity says something quite strong about the **leading** forcing. But the exact correction in §14 comes from a solution on a moving subspace. We do not have a variation-of-sign result for that term outside the perturbative regime.

\newpage

## 19. Without convexity: simultaneous design

Fix $N\ge1$ and distinct positive targets $k_1,\ldots,k_N$. Choose a layer thickness $d>0$ so large that with $z_i=e^{-d k_i}$,
$$
                          \prod_i(1+z_i)<2 .
$$
Let
$$
        P(z)=-\prod_{i=1}^N(z-z_i)=\sum_{j=0}^N c_j z^j .
$$
Then $c_N=-1$ and $\sum_{j<N}|c_j|<1$. Define $h=(N+1)d$ and let $f$ be continuous piecewise linear with $f(h)=0$ and slope $c_j$ on $jd<y<(j+1)d$. At a node $jd$ the half-width is $-d\sum_{m=j}^N c_m>0$ for $j\le N$. Thus the profile is positive before the keel and includes a single waterline.

The integral is
$$
                     I_f(k)=\frac{1-e^{-dk}}{k}P(e^{-dk}) .
$$
Each target is a simple zero. Vary the first $N$ slopes by a vector $p\in\mathbb R^N$, fixing the last slope at $-1$ and again prescribing terminal width zero. Small changes maintain positivity. The vector of $N$ leading values is now $A p$ with
$$
              A_{ij}=\frac{1-z_i}{k_i}z_i^j,\qquad
                 i=1,\ldots,N,\quad j=0,\ldots,N-1 .
$$
This is invertible by the Vandermonde formula. We next justify using the actual residuals as a continuous perturbation, so the same **exact** target values can be achieved.

\newpage

## 20. Continuity when the contour changes

Take a small closed ball of slope perturbations. Denote the profiles by $f_p$ and take the same $M$ in §11 larger than twice all their maximum widths. The trace and residual estimates are uniform on this ball since all slopes are uniformly bounded and the draft is fixed.

For fixed sufficiently small $\epsilon$, pull the right half-domains back to that for $p=0$ using
$$
       (x,y)\mapsto \big(x+\epsilon(f_p(y)-f_0(y))
                                      \chi(x/B),\ y\big),
$$
where $\chi=1$ through $1/2$ and $\chi=0$ on $[1,\infty)$, smooth and bounded. Narrow the ball if necessary so the horizontal derivative is at least $1/2$; here $\epsilon/B=1/M$. These are uniformly bi-Lipschitz and act as the identity on $x>B$. Hence after pullback the moment constraint is exactly the same one for all $p$ at each fixed target.

The bulk bilinear form changes by bounded matrix coefficients continuous in $p$ in $L^\infty$, since the map derivatives have that continuity. The free integral changes by a continuous horizontal Jacobian, and the boundary loading is given by the slopes themselves in depth coordinates. The forms and functionals therefore vary continuously in operator norm on the fixed energy space. Coercivity on the common moment kernel gives continuous dependence of the restricted solution by subtracting its two variational equations. Finally the same change of variables applies to $A_k$ in §14: it preserves $y$ and the cut $x=B$. The exact residuals at the targets are consequently continuous in $p$.

\newpage

## 21. From leading targets to exact targets

Write the vector of exact residuals divided by $\epsilon$ at the given frequencies as
$$
                        Ap+E_\epsilon(p).
$$
By §15, $\sup_p\|E_\epsilon(p)\|\le C\sqrt\epsilon$ on the fixed perturbation ball; the targets are fixed, so all lie within the coercive range for sufficiently small $\epsilon$. By §20 the map
$$
                           p\mapsto -A^{-1}E_\epsilon(p)
$$
is continuous and takes the ball into itself for sufficiently small $\epsilon$. Brouwer's theorem gives a fixed point $p_\epsilon=O(\sqrt\epsilon)$. All $N$ residuals then vanish. By §14 the single section with profile $\epsilon f_{p_\epsilon}$ is silent at all the prescribed wavenumbers. There is no assertion that it has no other zeros.

When $N\ge2$ the unperturbed slopes include a strict increase, since the polynomial has an alternating coefficient pattern ending with negative, positive, negative in the last three coefficients in increasing order. The increase persists for sufficiently small perturbations. These sections are therefore **not convex**.

For example at $d=1$, take $z_1=1/8,z_2=1/4$ for the two targets $\log8,\log4$. The slopes are $-1/32,3/8,-1$ at leading order, with nodal half-widths $21/32,5/8,1,0$. The first slope is negative and the second positive: there is a neck. This example illustrates the shape adjustment theorem, not a claim that the displayed unadjusted slopes are exact at finite width.

\newpage

## 22. How to check a proposed answer

For a positive answer, specify one admissible concave profile and two distinct positive wavenumbers or prove existence in that class. Check both equations on the **same** boundary, including the velocity normalization and decay. A sequence of designs changing shape between the two zeros is insufficient. One constructive approach would be two sign changes of an exact continuous scalar residual with verified error estimates and a valid reconstruction of the fields. If using the reduction of §14, coercivity or an appropriate replacement needs proof on the whole testing range.

A negative answer must exclude pairs even when the body bulges beyond the waterline, the frequencies are arbitrarily close, and one or both wavenumbers may be large compared to the inverse width. Fixed-frequency uniqueness for a stationary hull is a different assertion.

The companion programs check the following ingredients:

* **identities.py** checks the stream-potential relation, boundary conditions and curvature in §3, and illustrates the resultant test.
* **energy.py** independently integrates the identity in §4 in polar coordinates at 65 decimal digits.
* **designs.py** checks the leading shape data, simplicity and rank in §19 by rational arithmetic for rational exponential nodes. It also rejects invalid examples. It does not certify a positive width or compute the perturbation chosen by Brouwer's theorem.

None of these checks resolve the unrestricted convex two-frequency question. The functional estimates, operators and reconstruction require analytic review.

\newpage

## 23. Sources and scope

**[Y]** S. Yamashita, [A Study on Wave-Free Floating-Body Forms in Heaving Motion](https://doi.org/10.2534/jjasnaoe1968.1981.150_158), 1981, 158–165. See the summary and §2, especially the form calculations and discussion of diffraction. The two-frequency engineering objective is prior work. We ask about the necessity of losing convexity, with exact finite-energy fields.

**[M]** D. Maity, V. Ocqueteau and M. Tucsnak, [Scattering of water waves in presence of a partially immersed obstacle](https://arxiv.org/abs/2611.14215v1), §2 and Lemma 5.5. The vertical moment idea used in §7 is the classical John argument presented there. We apply it beyond the widest part and handle the rest by estimates, not by applying their fixed-obstacle theorem to prescribed heave.

V. Ocqueteau and M. Tucsnak, [On an initial value problem describing the small oscillations of a floating cylinder](https://arxiv.org/abs/2504.20523v3), (2.1)–(2.4), for the downward-coordinate convention and the distinction between vertical velocity data and the equation of motion.

H. A. Wolgamot et al., [Experimental observation of a near-motion-trapped mode: free motion in heave with negligible radiation](https://doi.org/10.1017/jfm.2015.669), (1)–(2). The independent resonance requirement for free motion is not imposed here.

The results in this note are proposed for review. They concern two-dimensional potential flow, not finite-length cylinders, viscous damping, surface tension or nonlinear free surfaces. The approaches in §§3–6, 7–10 and 11–21 address distinct restrictions on possible pairs and do not give a global count under convexity alone.
