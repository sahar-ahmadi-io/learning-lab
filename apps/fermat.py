import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", css_file="style.css")

@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt
    return mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    # Fermat's principle

    Light follows a few rules so faithfully that we stopped noticing them long ago.
    We see them every day and pass them by without a second glance, never asking
    how or why. Such as what?

    **1. Light travels in straight lines**

    In a laser tag arena, the fog makes the beams visible: each one is a
    perfectly straight line from the gun to its target. In any uniform
    material, like air, water, or glass, light goes from one point to another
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
    water and air. It bends to cut across the slower medium more directly, 
    trading a bit of angle for a smaller time penalty.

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

    **What we already know:** In a material with refractive index $n$, light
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
    # Zoom in around the best grid point for a more exact crossing point
    _fine = np.linspace(max(_x_best - 0.0025, 0), min(_x_best + 0.0025, _D), 2001)
    _x_best = _fine[np.argmin(travel_time(_fine, n1.value, n2.value))]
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
    _ax1.annotate("", xy=(0, 0.08), xytext=(_xu, 0.08), arrowprops=_arrow)
    _ax1.text(_xu / 2, 0.13, "x", ha="center", color="gray")
    _ax1.annotate("", xy=(_xu, 0.08), xytext=(_D, 0.08), arrowprops=_arrow)
    _ax1.text((_xu + _D) / 2, 0.13, "D − x", ha="center", color="gray")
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
    curve is **flat**. Shift the path a tiny bit and the travel time barely
    changes. That flat spot can be the bottom of a valley,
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
    ## A path at the top of a hill

    Now we know one property of the paths light takes. In our previous example,
    that path happened to be the quickest. Many people take Fermat's principle to
    mean that light always takes the quickest path. To clear up that
    misunderstanding, let me show you an example where light's path sits at the
    top of a hill. A local peak, not a valley.

    Take a circular mirror of radius $R$, like the inside of a ring, with its
    centre at O. Points A and B sit inside it, each a distance $a$ from the
    centre. Light leaves A, bounces off the mirror at a point P, and reaches B.
    The position of P on the mirror is set by the angle $\varphi$.
    
    Light travels through air the whole way, so its speed never changes and the
    travel time is simply the length of the path divided by $c$:

    $$
    T(\varphi) = \frac{1}{c}\Big(\sqrt{R^2 + a^2 + 2aR\cos\varphi}
    \;+\; \sqrt{R^2 + a^2 - 2aR\cos\varphi}\Big)
    $$


    **Try it:** move P around the mirror and watch the travel time on the right.
    How many flat spots can you find?
    """)
    return


@app.cell
def _(mo):
    phi_try = mo.ui.slider(0, 180, step=1, value=60, label="your reflection point φ (degrees)")
    phi_try
    return (phi_try,)


@app.cell
def _(mo, np, phi_try, plt):
    _R, _a = 1.0, 0.5

    def mirror_time(phi):
        # Path length A -> P -> B (c = 1, so it equals the time)
        return np.sqrt(_R**2 + _a**2 + 2 * _a * _R * np.cos(phi)) + np.sqrt(
            _R**2 + _a**2 - 2 * _a * _R * np.cos(phi)
        )

    def path(phi):
        return [-_a, _R * np.cos(phi), _a], [0, _R * np.sin(phi), 0]

    _phis = np.radians(np.linspace(0, 180, 721))
    _p = np.radians(phi_try.value)

    _fig, (_ax1, _ax2) = plt.subplots(1, 2, figsize=(10, 4.2))

    # Left: the mirror and three paths
    _t = np.linspace(0, 2 * np.pi, 400)
    _ax1.plot(_R * np.cos(_t), _R * np.sin(_t), color="gray", lw=3, alpha=0.5)
    _ax1.plot(*path(np.pi / 2), color="tab:purple", lw=2, label="top of the hill")
    _ax1.plot(*path(0), color="tab:green", lw=2, label="bottom of a valley")
    _ax1.plot(*path(_p), "--", color="tab:red", lw=1.5, label="your path")
    _ax1.plot([-_a, 0, _a], [0, 0, 0], "o", color="k", ms=4)
    _ax1.text(-_a - 0.05, 0.06, "A", ha="center")
    _ax1.text(_a + 0.05, 0.06, "B", ha="center")
    _ax1.text(0, 0.06, "O", ha="center")
    _ax1.text(_R * np.cos(_p) * 1.1, _R * np.sin(_p) * 1.1, "P", ha="center", color="tab:red")

    # Label the quantities used in the formula
    _arrow = dict(arrowstyle="<->", color="gray", lw=0.8)
    _ax1.annotate("", xy=(-_a, -0.12), xytext=(0, -0.12), arrowprops=_arrow)
    _ax1.text(-_a / 2, -0.27, "a", ha="center", color="gray")
    _ax1.annotate("", xy=(0, -0.12), xytext=(_a, -0.12), arrowprops=_arrow)
    _ax1.text(_a / 2, -0.27, "a", ha="center", color="gray")
    _ax1.annotate("", xy=(0, 0), xytext=(_R * np.cos(np.radians(235)), _R * np.sin(np.radians(235))),
                  arrowprops=dict(arrowstyle="<-", color="gray", lw=0.8))
    _ax1.text(-0.42, -0.5, "R", ha="center", color="gray")
    _ax1.plot([0, _R * np.cos(_p)], [0, _R * np.sin(_p)], ":", color="gray", lw=0.8)
    _arc = np.linspace(0, _p, 50)
    _ax1.plot(0.22 * np.cos(_arc), 0.22 * np.sin(_arc), color="gray", lw=0.8)
    _ax1.text(0.3 * np.cos(_p / 2), 0.3 * np.sin(_p / 2), "φ", ha="center", va="center", color="gray")

    _ax1.set_aspect("equal")
    _ax1.set_xlim(-1.25, 1.25)
    _ax1.set_ylim(-1.25, 1.25)
    _ax1.axis("off")
    _ax1.legend(loc="lower center", fontsize=7, ncol=3, bbox_to_anchor=(0.5, -0.12))
    _ax1.set_title("Paths from A to B via a circular mirror")

    # Right: T(phi)
    _deg = np.degrees(_phis)
    _ax2.plot(_deg, mirror_time(_phis), color="k")
    _ax2.plot(90, mirror_time(np.pi / 2), "o", color="tab:purple", label="top of the hill (φ = 90°)")
    _ax2.plot([0, 180], [mirror_time(0)] * 2, "o", color="tab:green", label="valleys (φ = 0° and 180°)")
    _ax2.plot(phi_try.value, mirror_time(_p), "o", color="tab:red", label=f"you: φ = {phi_try.value}°")
    _ax2.set_xlabel("reflection point φ (degrees)")
    _ax2.set_ylabel("travel time T(φ)  (c = 1)")
    _ax2.legend(fontsize=8, loc="lower center")
    _ax2.set_title("Travel time for each reflection point")
    _fig.tight_layout()
    # Live check: angle in and angle out, measured from the normal (the radius at P)
    _P = np.array([_R * np.cos(_p), _R * np.sin(_p)])
    _normal = -_P / _R
    _to_A = np.array([-_a, 0]) - _P
    _to_B = np.array([_a, 0]) - _P
    _cos_in = np.clip(_to_A @ _normal / np.linalg.norm(_to_A), -1.0, 1.0)
    _cos_out = np.clip(_to_B @ _normal / np.linalg.norm(_to_B), -1.0, 1.0)
    _angle_in = np.degrees(np.arccos(_cos_in))
    _angle_out = np.degrees(np.arccos(_cos_out))
    if abs(_angle_in - _angle_out) < 0.05:
        _verdict = "equal, so light really does travel from A to B this way."
    else:
        _verdict = "not equal, so light does not take this path."
    mo.vstack([
        _fig,
        mo.md(
            f"**Check:** at your P, angle in = {_angle_in:.1f}°, "
            f"angle out = {_angle_out:.1f}°: {_verdict}"
        ),
    ])
    return


@app.cell
def _(mo):
    mo.md(r"""
    The curve has three flat spots. Two are valleys: P at the side of the mirror,
    where light bounces straight back. One is the top of a hill: P at the top of
    the mirror, where the path is the **longest** of all its neighbours. Light
    takes all three, and each one obeys "angle in = angle out". Someone standing
    at B would see the light from A reflected in more than one place on the mirror.

    So light's path is not always the quickest. What all of them share is that the
    travel-time curve is flat there: they are all **stationary**.
    """)
    return


if __name__ == "__main__":
    app.run()
