import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
        # Fermat's principle and the calculus of variations

    Light follows a few rules so faithfully that we stopped noticing them long ago.
    We see them every day and pass them by without a second glance, never asking
    how or why. Like what, you may ask?

    **1. Light travels in straight lines**

    In a laser tag arena, the fog makes the beams visible: each one is a
    perfectly straight line from the gun to its target. In any uniform
    material, like air, water or glass, light goes from one point to another
    along a straight line.

    **2. Light bounces off a mirror at the same angle it arrives**

    Have you ever used a small pocket mirror to see something behind you?
    What are you relying on? Light from the object travels to the mirror and
    bounces off it toward your eye, and it always leaves the mirror at exactly
    the same angle it arrived. Angle in = angle out. That's why you can tilt the
    mirror until the thing you want to see lines up.

    **3. Light bends when it passes from one material into another**

    Have you ever dropped a coin in a pond and tried to pick it up? It looks
    close and easy to reach, yet your hand has to go deeper than you expected.
    The light from the coin bends as it leaves the water, so your eye traces it
    back to a spot that is shallower than where the coin really lies. This
    bending follows a precise rule called **Snell's law**.

    Let's look at the coin in the pond again. Light does not take the
    straight path we might expect: it bends! Why it bends is easiest to
    explain with the wave nature of light, which is a story for another page.
    For now, picture a car driving from asphalt onto sand at an angle: one front
    wheel reaches the sand before the other and slows down first, so the car
    swerves into a new direction. Light turns in a similar way whenever it
    crosses at an angle between two materials in which its speed differs, like
    water and air. It all comes down to speed: light spends more of its trip
    where it is fast, and less where it is slow.

    So what do these three have in common? In each case, light could have taken
    countless other paths from where it started to where it ended up. The path it
    actually takes is special in one way: its **travel time**.

    This is exactly the question Pierre de Fermat asked in the 17th century. He
    looked at the paths light takes and asked what they have in common. His
    answer is known today as **Fermat's principle**.
    
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## The special property of the path light takes

    Let's go back to light crossing from one material into another, as in the
    figure below. Light leaves point A, enters a second, optically denser
    material, and arrives at point B. It could take countless paths from A to B.
    To see what the path it actually takes has that the others don't, let's
    calculate how long each path takes. But how?

    **What we already know.** In a material with refractive index $n$, light
    moves at speed $v = c/n$, where $c$ is the speed of light in vacuum. Take one
    tiny step along the path, of length $ds$. It takes a tiny time

    $$
    dt = \frac{ds}{v} = \frac{n\,ds}{c} 
    $$

    using the value of $n$ where that step is. Adding up all the tiny steps from
    A to B gives the total travel time:

    $$
    T = \frac{1}{c}\int_A^B n\,ds 
    $$

    **Back to our example:** Here each path is two straight lines, and $n$ is
    constant along each one, so the integral becomes a simple sum: $n_1$ times the
    length of the first line, plus $n_2$ times the length of the second. A sits at
    height $h_1$, B at depth $h_2$, a horizontal distance $D$ away. If the ray
    crosses the surface at $x$:


    $$
    T(x) = \frac{1}{c}\Big(n_1\sqrt{x^2 + h_1^2} \;+\; n_2\sqrt{(D-x)^2 + h_2^2}\Big)
    $$




    **Try it:** drag $x$ yourself and find the bottom of the curve. Then change
    $n_2$ and watch the best crossing point move.
    """)
    return


@app.cell
def _(mo):
    n1 = mo.ui.slider(1.0, 2.5, step=0.05, value=1.0, label="n₁ (top)")
    n2 = mo.ui.slider(1.0, 2.5, step=0.05, value=1.5, label="n₂ (bottom)")
    x_try = mo.ui.slider(0.0, 2.0, step=0.01, value=1.5, label="your crossing point x")
    mo.hstack([n1, n2, x_try], justify="start")
    return n1, n2, x_try


@app.cell
def _(mo, n1, n2, np, plt, x_try):
    _h1, _h2, _D = 1.0, 1.0, 2.0

    def travel_time(x, a, b):
        # Optical path length (c = 1, so it equals the time)
        return a * np.sqrt(x**2 + _h1**2) + b * np.sqrt((_D - x) ** 2 + _h2**2)

    _xs = np.linspace(0, _D, 801)
    _T = travel_time(_xs, n1.value, n2.value)
    _x_best = _xs[np.argmin(_T)]
    _xu = x_try.value

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(10, 4))

    # Left: the geometry
    _ax1.axhspan(-1.4, 0, color="tab:blue", alpha=0.08 + 0.12 * (n2.value - 1))
    _ax1.axhspan(0, 1.4, color="tab:blue", alpha=0.08 * (n1.value - 1))
    _ax1.axhline(0, color="k", lw=0.8)
    _ax1.plot([0, _x_best, _D], [_h1, 0, -_h2], color="tab:green", lw=2, label="Fermat path")
    _ax1.plot([0, _xu, _D], [_h1, 0, -_h2], "--", color="tab:red", lw=1.5, label="your path")
    _ax1.plot([0, _D], [_h1, -_h2], "o", color="k")
    _ax1.text(0.05, _h1 + 0.08, "A")
    _ax1.text(_D - 0.12, -_h2 - 0.2, "B")
    # Label the distances used in the formula
    _arrow = dict(arrowstyle="<->", color="gray", lw=0.8)
    _ax1.annotate("", xy=(0, -1.3), xytext=(_D, -1.3), arrowprops=_arrow)
    _ax1.text(_D / 2, -1.25, "D", ha="center", color="gray")
    _ax1.annotate("", xy=(0, -0.08), xytext=(_xu, -0.08), arrowprops=_arrow)
    _ax1.text(_xu / 2, -0.25, "x", ha="center", color="gray")
    _ax1.annotate("", xy=(-0.12, 0), xytext=(-0.12, _h1), arrowprops=_arrow)
    _ax1.text(-0.26, _h1 / 2, "h₁", ha="center", color="gray")
    _ax1.annotate("", xy=(_D + 0.12, 0), xytext=(_D + 0.12, -_h2), arrowprops=_arrow)
    _ax1.text(_D + 0.26, -_h2 / 2, "h₂", ha="center", color="gray")
    _ax1.set_xlim(-0.4, _D + 0.4)
    _ax1.set_ylim(-1.4, 1.4)
    _ax1.set_aspect("equal")
    _ax1.legend(loc="upper right", fontsize=8)
    _ax1.set_title("Paths from A to B")

    # Right: T(x)
    _ax2.plot(_xs, _T, color="k")
    _ax2.plot(_x_best, _T.min(), "o", color="tab:green", label=f"minimum at x = {_x_best:.2f}")
    _ax2.plot(_xu, travel_time(_xu, n1.value, n2.value), "o", color="tab:red", label=f"you: x = {_xu:.2f}")
    _ax2.set_xlabel("crossing point x")
    _ax2.set_ylabel("travel time T(x)  (c = 1)")
    _ax2.legend(fontsize=8)
    _ax2.set_title("Travel time for each crossing point")
    _fig.tight_layout()

    _s1 = _x_best / np.hypot(_x_best, _h1)
    _s2 = (_D - _x_best) / np.hypot(_D - _x_best, _h2)
    mo.vstack([
        _fig,
        mo.md(
            f"**Check:** for light's path, $n_1\\sin\\theta_1 = {n1.value * _s1:.3f}$ and "
            f"$n_2\\sin\\theta_2 = {n2.value * _s2:.3f}$. The two sides of Snell's law match."
        ),
    ])
    return



@app.cell
def _(mo):
    mo.md(r"""
    **What makes light's path special?** This is what Fermat noticed. The path
    light takes is not special because its travel time is the smallest number:
    in other situations it isn't. It is special because there, the travel-time
    curve is **flat**. Shift the path a tiny bit and the travel time doesn't
    change, at least not at first. The flat spot can be the bottom of a valley,
    the top of a hill, or a saddle; here it happens to be a valley. Physicists
    call such a path **stationary**.

    A flat spot is where the slope of the curve is zero, and the slope of $T(x)$
    is $dT/dx$. So to find light's path, we set $dT/dx = 0$. That gives
    $n_1 \dfrac{x}{\sqrt{x^2+h_1^2}} = n_2 \dfrac{D-x}{\sqrt{(D-x)^2+h_2^2}}$,
    which is exactly **Snell's law**, $n_1\sin\theta_1 = n_2\sin\theta_2$.
    """)
    return

@app.cell
def _(mo):
    mo.md(r"""
    ## Part 2: when the unknown is a whole curve

    Now let the refractive index change *smoothly* with height, $n = n(y)$, as in
    air over a hot road (the mirage). There is no single crossing point to
    optimise any more. The unknown is the entire path $y(x)$, and the time is a
    **functional**, a number that depends on a whole function:

    $$
    T[y] = \frac{1}{c}\int_0^L n(y)\,\sqrt{1 + y'^2}\;dx ,
    \qquad\text{using } ds = \sqrt{1+y'^2}\,dx .
    $$

    **The key idea of the calculus of variations.** Take the best path $y(x)$ and
    add a small wiggle $\varepsilon\,\eta(x)$ that is zero at both ends. If $y$
    really is the best path, then *no* wiggle can change $T$ to first order in
    $\varepsilon$. Requiring that for every possible wiggle gives the
    **Euler–Lagrange equation** for $\mathcal{L}(y, y') = n(y)\sqrt{1+y'^2}$:

    $$
    \frac{\partial \mathcal{L}}{\partial y} - \frac{d}{dx}\frac{\partial \mathcal{L}}{\partial y'} = 0 .
    $$

    **A shortcut.** $\mathcal{L}$ does not depend on $x$ directly, so the
    Euler–Lagrange equation simplifies to a conserved quantity (the Beltrami identity):

    $$
    \mathcal{L} - y'\frac{\partial \mathcal{L}}{\partial y'} = \frac{n(y)}{\sqrt{1+y'^2}} = \text{constant}
    \quad\Longleftrightarrow\quad n(y)\cos\theta = \text{constant},
    $$

    where $\theta$ is the angle between the ray and the horizontal. This is
    Snell's law again, now holding at *every point* of a smoothly varying medium.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ### Watching the computer do the variation

    Below, the path is chopped into 40 straight pieces. The computer starts from
    a straight line and repeatedly nudges each point in whichever direction
    lowers the optical path length (gradient descent). That is the wiggle
    argument done by brute force.

    The index is $n(y) = 1 + g\,y$. With $g > 0$ the air is slower higher up, so
    the light dips down into the faster region. Move the **iteration** slider to
    watch the path relax, and check that $n\cos\theta$ becomes flat, as the
    Euler–Lagrange equation predicts.
    """)
    return


@app.cell
def _(mo):
    g = mo.ui.slider(-0.8, 0.8, step=0.05, value=0.6, label="index gradient g")
    step = mo.ui.slider(0, 6, step=1, value=6, label="iteration (log scale)")
    mo.hstack([g, step], justify="start")
    return g, step


@app.cell
def _(g, np):
    # Relax a discretised path toward minimum optical path length.
    CHECKPOINTS = [0, 10, 30, 100, 300, 1000, 4000]

    def relax(gradient, n_pts=40, length=1.0, iters=4000):
        x = np.linspace(0, length, n_pts + 1)
        dx = x[1] - x[0]
        y = np.zeros_like(x)
        history = {0: y.copy()}
        for k in range(1, iters + 1):
            dy = np.diff(y)
            s = np.sqrt(dx**2 + dy**2)               # length of each piece
            n_mid = 1 + gradient * (y[:-1] + y[1:]) / 2  # index at each piece
            # d(n*s)/dy for the two ends of each piece
            a = 0.5 * gradient * s
            b = n_mid * dy / s
            grad = np.zeros_like(y)
            grad[:-1] += a - b
            grad[1:] += a + b
            grad[0] = grad[-1] = 0.0                 # endpoints A and B stay fixed
            y -= 0.4 * dx * grad
            if k in CHECKPOINTS:
                history[k] = y.copy()
        return x, history

    x_path, history = relax(g.value)
    return CHECKPOINTS, history, x_path


@app.cell
def _(CHECKPOINTS, g, history, mo, np, plt, step, x_path):
    _k = CHECKPOINTS[step.value]
    _y = history[_k]
    _n = lambda yy: 1 + g.value * yy
    _opl = np.sum(_n((_y[:-1] + _y[1:]) / 2) * np.hypot(np.diff(x_path), np.diff(_y)))
    # n*cos(theta) on each straight piece: index at its midpoint, slope of the piece
    _x_mid = (x_path[:-1] + x_path[1:]) / 2
    _slope = np.diff(_y) / np.diff(x_path)
    _invariant = _n((_y[:-1] + _y[1:]) / 2) / np.sqrt(1 + _slope**2)

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(10, 4))

    _Y, _X = np.mgrid[-0.3:0.3:200j, 0:1:2j]
    _ax1.imshow(_n(_Y), extent=[0, 1, -0.3, 0.3], origin="lower", cmap="Blues",
                aspect="auto", vmin=0.7, vmax=1.3, alpha=0.6)
    _ax1.plot(x_path, history[0], ":", color="gray", label="start (straight line)")
    _ax1.plot(x_path, _y, "-o", ms=2.5, color="tab:orange", label=f"iteration {_k}")
    _ax1.set_ylim(-0.3, 0.3)
    _ax1.set_title(f"Path  (darker = higher n)   optical length = {_opl:.5f}")
    _ax1.legend(fontsize=8, loc="upper right")

    _ax2.plot(_x_mid, _invariant, color="tab:purple")
    _ax2.set_ylim(_invariant.mean() - 0.05, _invariant.mean() + 0.05)
    _ax2.set_xlabel("x")
    _ax2.set_title(r"$n\cos\theta$ along the path (flat once converged)")
    _fig.tight_layout()

    _spread = 100 * _invariant.std() / _invariant.mean()
    mo.vstack([_fig, mo.md(f"Spread of $n\\cos\\theta$ along the path: **{_spread:.3f}%**")])
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Check yourself

    1. In Part 1, set $n_1 = n_2$. Where is the minimum, and why?
    2. In Part 2, flip the sign of $g$. Which way does the path bend now, and
       where is the light travelling fastest?
    3. Why must the wiggle $\eta(x)$ be zero at A and B?
    4. Derive $\partial\mathcal{L}/\partial y'$ for $\mathcal{L} = n(y)\sqrt{1+y'^2}$
       and confirm the Beltrami expression above.
    """)
    return


if __name__ == "__main__":
    app.run()
