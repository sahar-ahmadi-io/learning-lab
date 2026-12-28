import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium", css_file="style.css")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    GREEN = "#3f7d4e"
    YELLOW = "#E0BE4F"
    MUTED = "#6b6a58"
    BROWN = "#b5651d"
    LINE = "#e6e1d3"

    plt.rcParams.update({
        "font.size": 9,
        "axes.edgecolor": MUTED,
        "axes.labelcolor": MUTED,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "figure.facecolor": "#FBF9F5",
        "axes.facecolor": "#FBF9F5",
    })
    return BROWN, GREEN, LINE, MUTED, YELLOW, mo, np, plt


@app.cell
def _(mo):
    mo.md(r"""
    # Light as a field

    In ray optics, we draw light as clean, straight lines. This is the picture
    behind Snell's law and [Fermat's principle](../fermat/). It works
    remarkably well in many situations, until it doesn't. Those lines only
    mark the direction light is travelling in. They are not the light itself.

    Around 1803, Thomas Young held a thin card in a beam of sunlight and found
    that light does things a simple ray cannot explain: the shadow was not
    plain, but crossed by bands of light and dark. In his lectures of 1807 he
    sketched the two-opening version of the setup, where light from a single
    source passes through two narrow openings side by side and reaches a
    screen beyond them.

    <figure style="margin: 1.5rem auto; max-width: 560px;">
      <img src="public/young-fig442.jpg" alt="Thomas Young's drawing of bright and dark bands behind two small openings" style="width: 100%; height: auto; display: block;">
      <figcaption style="font-size: 0.85em; color: #6b6259; margin-top: 0.5rem;">Thomas Young, <em>A Course of Lectures on Natural Philosophy and the Mechanical Arts</em> (London, 1807), vol. 1, Plate XXX, Fig. 442. Courtesy of The Linda Hall Library of Science, Engineering &amp; Technology (CC BY 4.0). Cropped and rotated by about 2° to level it.</figcaption>
    </figure>

    If light were just independent straight rays, we would expect two bright
    stripes on the screen, one behind each opening. Young's drawing shows
    something else: a whole series of bright and dark bands, with darkness in
    places either opening alone would have lit. Independent rays cannot
    produce that. So if light is not just rays marching along straight lines,
    what is it?

    ## Is light a wave?

    Young thought so. Waves can add together: where two crests arrive together
    they make a bigger one, and where a crest meets a trough they cancel. Light
    from the two openings arrives at the screen as two such waves. Where they
    meet crest to crest, the screen is bright; where they meet crest to trough,
    it goes dark. Independent straight rays can't cancel each other out, but
    waves can.

    Still, a wave is always a wave *of* something. Something has to rise and
    fall as it passes through. So the real question becomes: what is rising and
    falling?

    ## The field

    A **field** is a quantity that has a value at every point in space, and
    that value can change in time. The temperature in a room is one example:
    each point has a number. An **electric field** is the same kind of idea,
    except each point carries an arrow with both strength and direction (and
    for light, it is paired with a magnetic field).

    So what rises and falls is the field itself: at every point in space, its
    arrow grows, shrinks and flips direction. Light is not a line, straight or
    wavy. It is the field, rising and falling at every point.

    A point here is a mathematical point: it has no size. Choosing a point does
    not use up any space, just as the temperature at a point in the room does not.
    """)
    return




@app.cell
def _(mo):
    _html = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Electric and magnetic field arrows along a line</title>
<style>
  html { margin: 0; background: transparent; }
  body { max-width: 680px; margin: 0 auto; background: transparent; font-family: system-ui, -apple-system, "Segoe UI", sans-serif; color: #6b6a58; }
  canvas { width: 100%; aspect-ratio: 680 / 380; display: block; touch-action: none; cursor: grab; color: #6b6a58; }
  .ctl { display: flex; flex-wrap: wrap; align-items: center; gap: 16px; margin-top: 10px; font-size: 13px; }
  .ctl button { font: inherit; padding: 4px 12px; border: 1px solid #cfc9b8; border-radius: 6px; background: transparent; color: #3a3a30; cursor: pointer; }
  .sw { display: inline-block; width: 22px; height: 4px; border-radius: 2px; vertical-align: middle; margin-right: 6px; }
</style>
</head>
<body>
<canvas id="c" role="img" aria-label="Electric field arrows (green) and magnetic field arrows (brown) at points along a line, changing with time"></canvas>
<div class="ctl">
  <button id="pp" type="button">Pause</button>
  <label style="display:flex;align-items:center;gap:6px;cursor:pointer"><input type="checkbox" id="tips"> join the arrow tips</label>
  <button id="rs" type="button">Reset view</button>
  <span>drag to rotate</span>
</div>
<div class="ctl" style="margin-top:6px">
  <span><span class="sw" style="background:#3f7d4e"></span>electric field</span>
  <span><span class="sw" style="background:#b5651d"></span>magnetic field</span>
  <span>the line is the direction the light travels</span>
</div>
<script>
const cv=document.getElementById('c'),ctx=cv.getContext('2d');
const W=680,H=380,S=56,D=16,A=1.0,K=2*Math.PI/4,OM=2*Math.PI/4;
let yaw=1.15,pitch=0.28,t=0,playing=!matchMedia('(prefers-reduced-motion: reduce)').matches;
let sc=1;
function fit(){const w=cv.clientWidth||W,d=window.devicePixelRatio||1;sc=w/W;cv.width=Math.round(w*d);cv.height=Math.round(w*H/W*d);ctx.setTransform(sc*d,0,0,sc*d,0,0)}
function P(x,y,z){const ca=Math.cos(yaw),sa=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);
 const x1=x*ca+z*sa,z1=-x*sa+z*ca,y1=y*cp-z1*sp,z2=y*sp+z1*cp,f=D/(D-z2);
 return [W/2+x1*f*S,H/2-y1*f*S,z2]}
function arrow(p,q,c,w){const dx=q[0]-p[0],dy=q[1]-p[1],n=Math.hypot(dx,dy);if(n<2.5)return;
 const ux=dx/n,uy=dy/n,h=Math.min(9,n*0.8),bx=q[0]-ux*h,by=q[1]-uy*h;
 ctx.strokeStyle=c;ctx.fillStyle=c;ctx.lineWidth=w;ctx.lineCap='round';
 ctx.beginPath();ctx.moveTo(p[0],p[1]);ctx.lineTo(bx,by);ctx.stroke();
 ctx.beginPath();ctx.moveTo(q[0],q[1]);ctx.lineTo(bx-uy*h*0.42,by+ux*h*0.42);ctx.lineTo(bx+uy*h*0.42,by-ux*h*0.42);ctx.closePath();ctx.fill()}
function draw(){
 const col=getComputedStyle(cv).color;ctx.clearRect(0,0,W,H);
 const a0=P(0,0,-5.6),a1=P(0,0,5.8);
 ctx.strokeStyle=col;ctx.globalAlpha=0.55;ctx.setLineDash([3,4]);ctx.lineWidth=1;ctx.beginPath();ctx.moveTo(a0[0],a0[1]);ctx.lineTo(a1[0],a1[1]);ctx.stroke();ctx.setLineDash([]);ctx.globalAlpha=1;
 const showTips=document.getElementById('tips').checked;
 if(showTips){[['#3f7d4e',0],['#b5651d',1]].forEach(([c,k])=>{ctx.strokeStyle=c;ctx.globalAlpha=0.55;ctx.lineWidth=1.5;ctx.beginPath();
  for(let i=0;i<=160;i++){const z=-5+i*10/160,e=A*Math.cos(K*z-OM*t),p=k?P(-e,0,z):P(0,e,z);i?ctx.lineTo(p[0],p[1]):ctx.moveTo(p[0],p[1])}ctx.stroke();ctx.globalAlpha=1})}
 const items=[];for(let i=0;i<26;i++){const z=-5+i*0.4;items.push({z,d:P(0,0,z)[2]})}
 items.sort((a,b)=>a.d-b.d);
 for(const it of items){const z=it.z,e=A*Math.cos(K*z-OM*t),o=P(0,0,z);
  ctx.fillStyle=col;ctx.beginPath();ctx.arc(o[0],o[1],2.6,0,6.2832);ctx.fill();
  arrow(o,P(-e,0,z),'#b5651d',2.6);arrow(o,P(0,e,z),'#3f7d4e',2.6)}
 const q=P(0,0,5.8);arrow(P(0,0,5.2),q,col,1.5);
}
let last=0;function loop(ts){const dt=Math.min(0.05,(ts-last)/1000||0);last=ts;if(playing)t+=dt;draw();requestAnimationFrame(loop)}
let drag=null;
cv.addEventListener('pointerdown',e=>{drag=[e.clientX,e.clientY];cv.setPointerCapture(e.pointerId);cv.style.cursor='grabbing'});
cv.addEventListener('pointermove',e=>{if(!drag)return;yaw+=(e.clientX-drag[0])*0.01;pitch=Math.max(-1.3,Math.min(1.3,pitch+(e.clientY-drag[1])*0.01));drag=[e.clientX,e.clientY]});
cv.addEventListener('pointerup',()=>{drag=null;cv.style.cursor='grab'});
document.getElementById('pp').onclick=function(){playing=!playing;this.textContent=playing?'Pause':'Play'};
document.getElementById('rs').onclick=()=>{yaw=1.15;pitch=0.28};
if(!playing)document.getElementById('pp').textContent='Play';
window.addEventListener('resize',fit);fit();requestAnimationFrame(loop);
</script>
</body>
</html>
"""
    mo.vstack(
        [
            mo.iframe(_html, height="500px"),
            mo.Html(
                '<p style="font-size: 0.85em; color: #6b6259; margin: 0.5rem 0 0;">The electric field (green) and the magnetic field (brown) at points along one line, the direction the light travels. Drag to rotate. This is a simplified drawing of an ideal beam.</p>'
            ),
        ]
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    **The wavy line is not the light, and it is not a thing that wiggles.** It is
    a graph. Pick one line through space (usually the direction light travels). At
    each position along it, plot the field's value there. The height of the curve
    is the field's value, not a distance in space: the up-and-down of the curve is
    not a sideways movement or a size.

    There are two ways to read the same graph:

    - **As a snapshot in space.** Freeze time and walk along the line. The curve
      shows the field at each position. The spacing between repeats is the
      **wavelength**.
    - **As a recording in time.** Stand at one position and watch. The same curve,
      read against time, shows how the field there rises and falls. The time
      between repeats is the **period**.

    Move the two sliders and watch the same dot in both graphs.
    """)
    return


@app.cell
def _(mo):
    t_s = mo.ui.slider(0, 3, step=0.05, value=0.0, label="time t (in periods)", show_value=True)
    x_s = mo.ui.slider(0, 4, step=0.05, value=1.0, label="position x (in wavelengths)", show_value=True)
    mo.hstack([t_s, x_s], justify="start", gap=2)
    return t_s, x_s


@app.cell
def _(GREEN, MUTED, YELLOW, np, plt, t_s, x_s):
    _x = np.linspace(0, 4, 500)
    _t = np.linspace(0, 3, 500)
    _fig, (_a1, _a2) = plt.subplots(1, 2, figsize=(9.5, 3.2))

    _a1.plot(_x, np.cos(2 * np.pi * _x), color=MUTED, lw=1, ls="--", label="same field at t = 0")
    _a1.plot(_x, np.cos(2 * np.pi * (_x - t_s.value)), color=GREEN, lw=2.2, label="field now")
    _a1.plot([x_s.value], [np.cos(2 * np.pi * (x_s.value - t_s.value))], "o",
             color=YELLOW, mec=GREEN, ms=10, zorder=5)
    _a1.axhline(0, color=MUTED, lw=0.5)
    _a1.set_xlabel("position along the path (wavelengths)")
    _a1.set_ylabel("field value")
    _a1.set_title("Snapshot in space (time frozen)", color=MUTED, fontsize=10)
    _a1.legend(frameon=False, loc="upper center", fontsize=8, ncol=2)
    _a1.set_ylim(-1.5, 2.0)

    _a2.plot(_t, np.cos(2 * np.pi * (x_s.value - _t)), color=GREEN, lw=2.2)
    _a2.plot([t_s.value], [np.cos(2 * np.pi * (x_s.value - t_s.value))], "o",
             color=YELLOW, mec=GREEN, ms=10, zorder=5)
    _a2.axhline(0, color=MUTED, lw=0.5)
    _a2.set_xlabel("time (periods)")
    _a2.set_ylabel("field value")
    _a2.set_title("Recording in time (place fixed)", color=MUTED, fontsize=10)
    _a2.set_ylim(-1.5, 1.5)

    _fig.tight_layout()
    plt.close(_fig)
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    **What "travelling" means:** Move the time slider. The pattern in the left graph shifts forward: each value now appears a little further along the path. The dot never moves sideways, because at every point the field only rises and falls in place. No piece of the field is carried along. What travels is the pattern, and with it the energy.

    **Then what is "wave"?** It is not an object. It names how the field behaves: how the field changes at one point depends on its neighbours, so a change at one place shows up at the next place a moment later, and then the next. Light is the field, and the field behaves as a wave by obeying the wave equation,

    $$
    \frac{\partial^2 E}{\partial t^2} = c^2\,\nabla^2 E .
    $$

    James Clerk Maxwell showed in 1865 that his equations for the electric and magnetic fields lead to this equation, with a speed $c$ matching the measured speed of light. Heinrich Hertz confirmed it in experiments between 1886 and 1888.

    Take a pattern moving forward along $z$ without changing shape, $E = f(z - vt)$. The left side gives $v^2 f''$ and the right side gives $c^2 f''$. They agree only when $v = c$. So the rule allows a pattern to travel, and it fixes the speed: $c$ in vacuum, and $c/n$ in glass.

    **And the straight line?** For a laser beam, the field's energy flows in one direction, and the line marks that direction. It is not a single thin ray of light, but a label for where the energy goes. The picture applies to a source that emits a narrow, nearly parallel beam, and only when the beam and everything it meets are much larger than the wavelength. In that limit the field picture simplifies to straight lines.

    So the wavy line and the straight line answer two different questions:

        - **Wave optics:** what is the field doing along this path?
        - **Ray optics:** where is the energy going?
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Light comes in wave trains

    Take one point in space and watch the field there. An atom emits light only while it is excited, and after a short time $\tau$ it has released its energy and goes silent. At a fixed point, the field is therefore a burst of oscillation lasting $\tau$, then nothing.

    The burst does not stay at that point. It moves away from the source at speed $c$. Put the source at $z = 0$ and start the emission at $t = 0$. At time $t$, the front of the burst is at $z = c\,t$, and its back is at $c\,(t - \tau)$. The burst fills the stretch between them, so its length is
            $$L = c\,\tau .$$
    Front and back move at the same speed, so the length does not change as the burst travels. The piece of wave is called a wave train. Its length $L$ sets the coherence length: the distance over which one train keeps a single phase.

    Within the train, the phase advances at a steady rate along the path: a point a distance $z$ further on lags the source by the time $z/c$. The train ends where the emission stops, and the next train starts with a new phase, unrelated to the one before. Two parts of a beam interfere clearly only when their path difference is smaller than $L$. Beyond that, the phases no longer line up, and the fringes fade.

    In a beam of cross-section $A$, the area the beam covers perpendicular to its direction, one train fills a cylinder of volume
            $$V = A\,L = A\,c\,\tau .$$

    The length of a train depends on the source. For an atom it is set by how long the atom stays excited.

    For sunlight, τ is no longer the emission time of one atom. It is set by the spread of wavelengths in the light: a broader spectrum gives a shorter coherence time. The published values for the coherence time of sunlight vary widely, from 0.6 fs to tens of femtoseconds. Ricketti, Gauger and Fedrizzi measured it in Edinburgh with a Michelson interferometer, for sunlight filtered by the atmosphere and the measuring apparatus. Their two values differ in how they measure the width of the coherence function, which shows how strongly the field stays correlated with itself after a delay. The two values below come from the same measurement:

        - With Wolf's definition of width, $\tau = 1.12 \pm 0.04$ fs, giving a coherence length $c\tau \approx 0.34\,\mu\text{m}$.
        - With Mandel's definition of width, $\tau = 1.08 \pm 0.04$ fs, giving a coherence length $c\tau \approx 0.32\,\mu\text{m}$.

    Both values come from Ricketti, Gauger and Fedrizzi, *Scientific Reports* 12, 5438 (2022). Any coherence time should be quoted together with its definition.

    """)
    return


@app.cell
def _(mo):
    src_d = mo.ui.dropdown(
        options={
            "Sunlight (about 3 fs)": 3.3e-15,
            "An LED (about 30 fs)": 3e-14,
            "A single atom (about 10 ns)": 1e-8,
            "A helium-neon laser (about 1 ns)": 1e-9,
            "A very stable laser (about 1 µs)": 1e-6,
        },
        value="A single atom (about 10 ns)",
        label="Source",
    )
    dia_s = mo.ui.slider(0.1, 5, step=0.1, value=1.0, label="beam width (mm)", show_value=True)
    mo.hstack([src_d, dia_s], justify="start", gap=2)
    return dia_s, src_d


@app.cell
def _(BROWN, GREEN, MUTED, YELLOW, dia_s, mo, np, plt, src_d):
    _c = 3.0e8
    _lam = 550e-9
    _names = ["Sunlight", "LED", "He-Ne laser", "Single atom", "Stable laser"]
    _dts = [3.3e-15, 3e-14, 1e-9, 1e-8, 1e-6]
    _Ls = [_c * d for d in _dts]
    _dt = src_d.value
    _L = _c * _dt
    _n = _L / _lam
    _d_m = dia_s.value * 1e-3
    _V_m3 = np.pi * (_d_m / 2) ** 2 * _L

    def _fmt_len(L):
        if L >= 1000:
            return f"{L / 1000:.3g} km"
        if L >= 1:
            return f"{L:.3g} m"
        if L >= 1e-2:
            return f"{L * 100:.3g} cm"
        if L >= 1e-3:
            return f"{L * 1e3:.3g} mm"
        return f"{L * 1e6:.3g} µm"

    def _fmt_vol(V):
        cm3 = V * 1e6
        if cm3 >= 1:
            return f"{cm3:.2g} cm³"
        return f"{cm3 * 1e3:.2g} mm³"

    _fig, _ax = plt.subplots(figsize=(8.5, 2.6))
    for _i, (_nm, _l) in enumerate(zip(_names, _Ls)):
        _sel = abs(_l - _L) / _L < 1e-6
        _ax.hlines(_i, 1e-7, _l, color=GREEN if _sel else YELLOW, lw=6 if _sel else 4, alpha=1 if _sel else 0.7)
    _ax.set_xscale("log")
    _ax.set_yticks(range(len(_names)))
    _ax.set_yticklabels(_names)
    _ax.set_xlim(1e-7, 1e4)
    _ax.set_xticks([1e-6, 1e-3, 1, 1e3])
    _ax.set_xticklabels(["1 µm", "1 mm", "1 m", "1 km"])
    _ax.set_xlabel("length of one wave train (log scale)")
    _fig.tight_layout()
    plt.close(_fig)

    _text = mo.md(
        f"""
        One wave train from this source is about **{_fmt_len(_L)}** long, which is about
        **{_n:,.0f} wavelengths** of green light. If it travels in a beam
        {dia_s.value:g} mm wide, the region it fills is about
        **{_fmt_vol(_V_m3)}**.
        """
    )
    mo.vstack([_fig, _text])
    return


@app.cell
def _(mo):
    mo.md(r"""
    For this measured sunlight, one wave train is about 0.34 µm long, or about 0.6 wavelengths of green light. In a 5 mm beam, the region one train fills is about 0.007 mm³.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Adding fields

    When light from two places arrives at the same point, the fields **add**, point
    by point, only where they overlap. What the sum looks like depends on whether the
    two are *in step* (crests together) or *out of step* (one's crest meets the
    other's trough).

    Your eye cannot follow the field's rise and fall; it responds to the **size of
    the swing**, averaged in time (strictly, to the average of the field squared,
    which grows as swing²).

    Slide the phase difference between two waves arriving at one point.
    """)
    return


@app.cell
def _(mo):
    phase_s = mo.ui.slider(0, 360, step=5, value=0, label="phase difference (degrees)", show_value=True)
    phase_s
    return (phase_s,)


@app.cell
def _(GREEN, MUTED, YELLOW, np, phase_s, plt):
    _t = np.linspace(0, 3, 600)
    _phi = np.deg2rad(phase_s.value)
    _w1 = np.cos(2 * np.pi * _t)
    _w2 = np.cos(2 * np.pi * _t - _phi)
    _fig, (_a1, _a2) = plt.subplots(1, 2, figsize=(9.5, 3.2), gridspec_kw={"width_ratios": [1.6, 1]})
    _a1.plot(_t, _w1, color=MUTED, lw=3, alpha=0.5, label="wave 1")
    _a1.plot(_t, _w2, color=YELLOW, lw=1.8, label="wave 2")
    _a1.plot(_t, _w1 + _w2, color=GREEN, lw=2.4, label="sum (what the point feels)")
    _a1.axhline(0, color=MUTED, lw=0.5)
    _a1.set_ylim(-2.3, 3.0)
    _a1.set_xlabel("time (periods) at one point")
    _a1.set_ylabel("field value")
    _a1.legend(frameon=False, loc="upper center", fontsize=8, ncol=3)

    _ph = np.linspace(0, 360, 361)
    _b = np.cos(np.deg2rad(_ph) / 2) ** 2
    _a2.plot(_ph, _b, color=GREEN, lw=2)
    _a2.plot([phase_s.value], [np.cos(_phi / 2) ** 2], "o", color=YELLOW, mec=GREEN, ms=10)
    _a2.set_xticks([0, 90, 180, 270, 360])
    _a2.set_xlabel("phase difference (degrees)")
    _a2.set_ylabel("brightness (1 = in step)")
    _fig.tight_layout()
    plt.close(_fig)
    _fig
    return


@app.cell
def _(mo):
    n_s = mo.ui.slider(2, 50, step=1, value=10, label="number of waves N", show_value=True)
    mo.vstack([
        mo.md(r"""
        Real sources give many waves with unrelated phases. How bright is the
        sum of $N$ waves of equal size?
        """),
        n_s,
    ])
    return (n_s,)


@app.cell
def _(mo, n_s, np):
    _N = n_s.value
    _rng = np.random.default_rng(1)
    _ph = _rng.uniform(0, 2 * np.pi, size=(4000, _N))
    _rand = float(np.mean(np.abs(np.exp(1j * _ph).sum(axis=1)) ** 2))
    mo.md(
        f"""
        - all {_N} waves **in step**: brightness $N^2$ = **{_N ** 2}**
        - all {_N} with **random phases**: brightness about $N$ = **{_rand:.1f}**
          (averaged over 4000 random draws)

        Random phases add up brightness; in-step waves add up *fields*, which is why a
        laser can be so much more intense than a lamp of the same total power spread over
        the same spot.
        """
    )
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Back to Fermat: why the stationary path?

    In the first lesson, light went from A to B by a path where the travel time is
    *stationary*. The field picture says why.

    Imagine every possible crossing point $x$ on the surface. Each one carries a
    contribution to the field at B, and the contribution arrives with a timing set by
    the path's travel time $T(x)$. The graph below plots each contribution's value at B
    (as $\cos(2\pi cT/\lambda)$) for every crossing point, and below it the running sum.

    Where $T(x)$ is flat (at the stationary path), neighbouring crossing points arrive
    together, so their contributions add. Everywhere else, the timing changes quickly
    from one crossing point to the next, and the contributions alternate up and down and
    cancel. Make the wavelength smaller and the cancelling gets stronger: the lines of
    geometric optics appear.
    """)
    return


@app.cell
def _(mo):
    lam_s = mo.ui.slider(0.01, 0.2, step=0.01, value=0.05, label="wavelength (same units as the geometry)", show_value=True)
    lam_s
    return (lam_s,)


@app.cell
def _(GREEN, MUTED, YELLOW, lam_s, np, plt):
    _n1, _n2, _h1, _h2, _D = 1.0, 1.5, 1.0, 1.0, 2.0
    _x = np.linspace(-2, 4, 6001)
    _L = _n1 * np.sqrt(_x**2 + _h1**2) + _n2 * np.sqrt((_D - _x) ** 2 + _h2**2)
    _xs = _x[np.argmin(_L)]
    _contrib = np.cos(2 * np.pi * _L / lam_s.value)
    _run = np.cumsum(_contrib) * (_x[1] - _x[0])
    _fig, (_a1, _a2) = plt.subplots(2, 1, figsize=(9, 4.4), sharex=True)
    _a1.plot(_x, _contrib, color=GREEN, lw=0.8)
    _a1.axvline(_xs, color=YELLOW, lw=2, alpha=0.8)
    _a1.set_ylabel("contribution at B")
    _a2.plot(_x, _run, color=GREEN, lw=2)
    _a2.axvline(_xs, color=YELLOW, lw=2, alpha=0.8)
    _a2.set_ylabel("running sum")
    _a2.set_xlabel("crossing point x   (yellow line: the stationary path)")
    _fig.tight_layout()
    plt.close(_fig)
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    The running sum changes sharply around the yellow line and then barely moves: nearly
    everything that reaches B comes from crossing points near the stationary path. (The
    wiggles at the far ends come from stopping the sum there.) That is Fermat's principle,
    seen from the field's side.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Why an opening changes the direction

    Back in the dark room: why does a thin slit make the stripe wider? Here is the
    mechanism.

    The field obeys the **wave equation**,

    $$
    \frac{\partial^2 E}{\partial t^2} = c^2\,\nabla^2 E .
    $$

    The symbol $\nabla^2$ (the **Laplacian**) measures how much the field at a point
    differs from the average of its neighbours, in all three directions. So the rule
    says: **each point is driven by its difference from its neighbours.** (For a single
    frequency this becomes the **Helmholtz equation**; stepping the rule forward on a
    grid is the **finite-difference time-domain**, or **FDTD**, method.)

    - **Inside a wide beam,** a point's sideways neighbours have the same value as it
      does. There is no difference, so nothing pushes the field sideways. The beam goes
      straight.
    - **At an opening,** a point just outside has an oscillating neighbour inside and
      nothing on the other side. Now there *is* a difference, so the field is pushed
      sideways, and the light spreads.

    A sharper variation across the beam gives a larger sideways push. A variation that
    repeats every distance $d$ spreads by $\sin\theta = \lambda/d$. For a slit of width
    $a$, the first dark direction is

    $$
    \sin\theta = \frac{\lambda}{a} .
    $$

    A narrower opening gives a wider spread. This is also why light cannot stay narrower
    than about a wavelength.

    Below, the wave equation is stepped on a grid. A wave arrives from the left at a wall
    with an opening. We watch three probe points behind the wall and plot the swing of the
    field along a line behind it. Try different widths.
    """)
    return


@app.cell
def _(np):
    _cache = {}

    def run_slit(a_over_lam, lam=8, nx=210, ny=240, wx=70, px=180, steps=640):
        key = (a_over_lam, lam, nx, ny, wx, px, steps)
        if key in _cache:
            return _cache[key]
        c2 = 0.25                      # (c dt / dx)^2, with dt = dx / (2c)
        w = 2 * np.pi * 0.5 / lam      # phase advance per step
        xs = 30
        u = np.zeros((nx, ny), np.float32)
        up = u.copy()
        s = np.zeros((nx, ny), np.float32)
        edge = 24
        for k in range(edge):
            v = 0.12 * ((edge - k) / edge) ** 2
            s[k, :] = np.maximum(s[k, :], v)
            s[nx - 1 - k, :] = np.maximum(s[nx - 1 - k, :], v)
            s[:, k] = np.maximum(s[:, k], v)
            s[:, ny - 1 - k] = np.maximum(s[:, ny - 1 - k], v)
        keep = 1 - s
        wall = np.zeros((nx, ny), bool)
        wall[wx:wx + 3, :] = True
        a = int(round(a_over_lam * lam))
        y0 = ny // 2
        wall[wx:wx + 3, y0 - a // 2:y0 - a // 2 + a] = False
        D = px - wx
        pred = D * np.tan(np.arcsin(1 / a_over_lam))
        y_tr = [y0, y0 + int(round(pred / 2)), y0 + int(round(pred))]
        period = int(round(2 * np.pi / w))
        rec_from = steps - 3 * period
        lo = np.full(ny, 1e9, np.float32)
        hi = np.full(ny, -1e9, np.float32)
        traces = []
        for n in range(steps):
            lap = np.zeros_like(u)
            lap[1:-1, 1:-1] = (u[2:, 1:-1] + u[:-2, 1:-1] + u[1:-1, 2:] + u[1:-1, :-2]
                               - 4 * u[1:-1, 1:-1])
            un = 2 * u - up + c2 * lap
            un[xs, :] += 0.5 * np.sin(w * n)
            un *= keep
            un[wall] = 0
            up = u * keep
            u = un
            if n >= rec_from:
                col = u[px, :]
                lo = np.minimum(lo, col)
                hi = np.maximum(hi, col)
                traces.append([u[px, y] for y in y_tr])
        out = {
            "swing": (hi - lo) / 2,
            "traces": np.array(traces),
            "y_tr": y_tr,
            "y0": y0,
            "pred": pred,
            "wall": (wx, a, ny),
            "px": px,
            "period_steps": period,
            "lam": lam,
        }
        _cache[key] = out
        return out

    return (run_slit,)


@app.cell
def _(mo):
    a_s = mo.ui.slider(2.0, 4.0, step=0.5, value=3.0, label="opening width a (in wavelengths)",
                       show_value=True, debounce=True)
    a_s
    return (a_s,)


@app.cell
def _(GREEN, MUTED, YELLOW, a_s, np, plt, run_slit):
    _r = run_slit(a_s.value)
    _y0, _pred, _lam = _r["y0"], _r["pred"], _r["lam"]
    _wx, _a, _ny = _r["wall"]
    _px = _r["px"]
    _fig, (_a0, _a1, _a2) = plt.subplots(1, 3, figsize=(11.5, 3.4), gridspec_kw={"width_ratios": [0.8, 1.3, 1.3]})

    # setup sketch
    _a0.plot([0, 0], [0, _ny], color=MUTED, lw=0)
    _gap_lo, _gap_hi = _y0 - _a / 2, _y0 + _a / 2
    _a0.plot([_wx, _wx], [0, _gap_lo], color=MUTED, lw=4)
    _a0.plot([_wx, _wx], [_gap_hi, _ny], color=MUTED, lw=4)
    _a0.annotate("", xy=(_wx - 6, _y0), xytext=(8, _y0), arrowprops=dict(arrowstyle="->", color=YELLOW, lw=2))
    _a0.text(10, _y0 + 8, "wave in", color=MUTED, fontsize=8)
    _a0.axvline(_px, color=GREEN, lw=1, ls=":")
    for _i, _yy in enumerate(_r["y_tr"]):
        _a0.plot([_px], [_yy], "o", color=[GREEN, YELLOW, MUTED][_i], mec=GREEN, ms=8)
        _a0.text(_px + 5, _yy - 4, f"P{_i + 1}", color=MUTED, fontsize=8)
    _a0.set_xlim(0, 210)
    _a0.set_ylim(0, _ny)
    _a0.set_aspect("equal")
    _a0.axis("off")
    _a0.set_title("setup (top view)", color=MUTED, fontsize=10)

    # probe waveforms
    _tt = np.arange(_r["traces"].shape[0]) * 0.5 / _lam   # time in periods
    for _i in range(3):
        _a1.plot(_tt, _r["traces"][:, _i], color=[GREEN, YELLOW, MUTED][_i], lw=2 if _i == 0 else 1.6, label=f"P{_i + 1}")
    _a1.axhline(0, color=MUTED, lw=0.5)
    _a1.set_xlabel("time (periods)")
    _a1.set_ylabel("field value")
    _a1.set_title("field over time at three points", color=MUTED, fontsize=10)
    _a1.legend(frameon=False, fontsize=8, loc="upper center", ncol=3)
    _a1.set_ylim(-1.3, 1.7)

    # swing profile
    _y = np.arange(_ny) - _y0
    _sw = _r["swing"]
    _m = np.abs(_y) <= 110
    _a2.plot(_y[_m], _sw[_m] / _sw.max(), color=GREEN, lw=2)
    for _s in (-1, 1):
        _a2.axvline(_s * _pred, color=YELLOW, lw=1.8, ls="--")
    _a2.set_xlabel("sideways position behind the opening (cells)")
    _a2.set_ylabel("swing, relative to the largest")
    _a2.set_title(r"swing of the field; dashed: $\sin\theta=\lambda/a$", color=MUTED, fontsize=10)
    _fig.tight_layout()
    plt.close(_fig)
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    The dashed lines are the first dark directions predicted by $\sin\theta = \lambda/a$,
    and the simulation, which only knows the neighbour rule, puts its first dips close to
    them. Narrow the opening and the whole pattern widens. At P3 (the first dark spot) the
    field is nearly still.

    ## Rays or fields? It depends on size

    The same field gives straight lines or spreading patterns depending on one comparison:
    the size of what the light meets against its wavelength $\lambda$. For objects much
    bigger than $\lambda$ (a window, a lens a few centimetres across), the spread
    $\lambda/a$ is tiny, and straight lines are an excellent description. For objects
    near $\lambda$ in size, the spread is large and only the field picture works. The
    smallest spot light can be focused to is about $\lambda/(2\sin\theta)$, roughly 200 nm
    for visible light, the Abbe limit.
    """)
    return


@app.cell
def _(mo):
    mo.md(r"""
    ## Aberration

    A lens or a mirror that focuses light has a job: make every path from a point to
    its image have the same travel time. That is Fermat's principle again, and it is also
    the field's condition: **a focus is a point where the fields from all paths arrive in
    step.**

    **Aberration is when they don't.** If paths through different parts of the lens differ
    in travel time by a sizeable fraction of a period, their contributions no longer add up
    at the focus, and the spot blurs. As a rule of thumb, an image stays sharp while the
    path lengths differ by less than about a quarter of a wavelength.

    **A spherical mirror** shows it. Its paraxial focus is only exact for rays close to the
    axis. Rays farther out take a slightly different time to reach the same point. The graph
    shows that difference, in wavelengths, against how far from the axis the ray hits
    (mirror radius 200 mm, green light). The shaded band is the quarter-wavelength rule.
    """)
    return


@app.cell
def _(mo):
    ap_s = mo.ui.slider(1, 15, step=0.5, value=8, label="aperture radius (mm)", show_value=True)
    ap_s
    return (ap_s,)


@app.cell
def _(GREEN, MUTED, YELLOW, ap_s, mo, np, plt):
    _R = 200.0       # mm
    _lam_mm = 550e-6  # mm
    _h = np.linspace(0, 15, 600)
    _z = _R - np.sqrt(_R**2 - _h**2)
    _dl = -_z + np.sqrt((_R / 2 - _z) ** 2 + _h**2) - _R / 2     # path difference vs the axis ray, mm
    _dl_w = _dl / _lam_mm

    _H = ap_s.value
    _hh = np.linspace(0, _H, 2000)
    _zz = _R - np.sqrt(_R**2 - _hh**2)
    _dd = -_zz + np.sqrt((_R / 2 - _zz) ** 2 + _hh**2) - _R / 2
    _amp = np.abs(np.trapezoid(np.exp(2j * np.pi * _dd / _lam_mm) * _hh, _hh)) / (_H**2 / 2)
    _strehl = _amp**2

    _fig, _ax = plt.subplots(figsize=(8.5, 3.2))
    _ax.axhspan(-0.25, 0.25, color=YELLOW, alpha=0.25, label="within λ/4")
    _ax.plot(_h, _dl_w, color=GREEN, lw=2)
    _ax.axvline(_H, color=MUTED, lw=1, ls="--")
    _ax.set_xlabel("distance of the ray from the axis (mm)")
    _ax.set_ylabel("path difference (wavelengths)")
    _ax.legend(frameon=False, loc="upper left", fontsize=8)
    _fig.tight_layout()
    plt.close(_fig)
    mo.vstack([
        _fig,
        mo.md(
            f"""
            With an aperture radius of **{_H:g} mm**, the outermost ray is
            **{abs(_dd[-1]) / _lam_mm:.2f} wavelengths** off. The fields from the whole aperture,
            added at the paraxial focus, give **{_strehl * 100:.0f}%** of the brightness a perfect
            mirror would give.
            """
        ),
    ])
    return


@app.cell
def _(mo):
    mo.md(r"""
    **Chromatic aberration** comes from the glass itself. Glass slows different colours by
    different amounts, so the lens bends each colour slightly differently, and each colour
    reaches its in-step condition at its own focus. The field of each colour adds up
    perfectly, but at a different place.
    """)
    return


@app.cell
def _(BROWN, GREEN, MUTED, plt, np):
    # Cauchy approximation for a common crown glass (BK7-like): n = A + B / lambda^2 (lambda in micrometres)
    _A, _B = 1.5046, 0.0042
    _f0 = 100.0
    _n_d = _A + _B / 0.5876**2
    _cols = [("blue (450 nm)", 0.450, "#6a4c93"), ("green (550 nm)", 0.550, GREEN), ("red (650 nm)", 0.650, BROWN)]
    _fig, _ax = plt.subplots(figsize=(8.5, 1.9))
    _fs = []
    for _nm, _w, _c in _cols:
        _n = _A + _B / _w**2
        _f = _f0 * (_n_d - 1) / (_n - 1)
        _fs.append(_f)
        _ax.plot([_f], [0], "o", color=_c, ms=12)
        _ax.text(_f, 0.5, _nm, color=_c, ha="center", fontsize=8)
    _ax.hlines(0, min(_fs) - 0.4, max(_fs) + 0.4, color=MUTED, lw=1)
    _ax.set_ylim(-0.6, 1.2)
    _ax.set_yticks([])
    _ax.spines["left"].set_visible(False)
    _ax.set_xlabel("focus position along the axis (mm), thin lens of 100 mm focal length")
    _fig.tight_layout()
    plt.close(_fig)
    _fig
    return


@app.cell
def _(mo):
    mo.md(r"""
    Diffraction (the opening effect) and chromatic aberration are different things: a perfect
    lens still has a smallest spot because of diffraction, and a lens made of glass that
    treated every colour alike would still show spherical aberration if its surface were
    wrong. Each gets its own page later. For now, the one idea: **a focus is the place where
    the fields arrive in step, and aberration is when they don't.**

    ## Recap

    - **The field is what light is.** A quantity with a value at every point in space,
      which can change in time.
    - **The wavy line** says what the field is doing along a path, as a snapshot in space
      or a recording in time.
    - **The straight line** says where its energy goes. It works when what the light meets
      is much bigger than the wavelength.
    - **Where the line fails** (openings, tiny objects, focusing), the neighbour rule of the
      wave equation spreads the field, and the fields from different paths adding up in or
      out of step decide the result.

    How the field's energy arrives in lumps, one at a time, is the next lesson.
    """)
    return


if __name__ == "__main__":
    app.run()
