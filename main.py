import numpy as np
import matplotlib.pyplot as plt
import matplotlib.animation as animation
from matplotlib.widgets import Slider, Button, RadioButtons

PRESETS = {
    "Spots":       (0.055, 0.062),
    "Stripes":     (0.035, 0.065),
    "Labyrinth":   (0.025, 0.060),
    "Mitosis":     (0.016, 0.048),
    "Worms":       (0.062, 0.061),
    "Fingerprint": (0.042, 0.059),
}

SNAPSHOTS = [0, 100, 200, 500]

N     = 256
Du    = 0.21
Dv    = 0.105
STEPS = 10


def init_grid(n=N):
    U = np.ones((n, n), dtype=np.float32)
    V = np.zeros((n, n), dtype=np.float32)
    for cy, cx in [(n//2, n//2), (n//4, n//4), (3*n//4, n//4),
                   (n//4, 3*n//4), (3*n//4, 3*n//4)]:
        r = max(4, n // 32)
        U[cy-r:cy+r, cx-r:cx+r] = 0.5
        V[cy-r:cy+r, cx-r:cx+r] = 0.25
    return U, V


def init_random(n=N):
    rng = np.random.default_rng()
    U = np.ones((n, n), dtype=np.float32)
    V = np.zeros((n, n), dtype=np.float32)
    for _ in range(25):
        cy, cx = rng.integers(10, n - 10, size=2)
        r = rng.integers(3, 8)
        U[cy-r:cy+r, cx-r:cx+r] = 0.5
        V[cy-r:cy+r, cx-r:cx+r] = 0.25 + rng.uniform(-0.02, 0.02)
    return U, V


def laplacian(A):
    return (np.roll(A, 1, 0) + np.roll(A, -1, 0) +
            np.roll(A, 1, 1) + np.roll(A, -1, 1) - 4 * A)


def step_sim(U, V, f, k, Du, Dv):
    uvv = U * V * V
    U2 = np.clip(U + Du * laplacian(U) - uvv + f * (1 - U), 0, 1)
    V2 = np.clip(V + Dv * laplacian(V) + uvv - (f + k) * V, 0, 1)
    return U2, V2


def run_steps_batch(U, V, f, k, Du, Dv, n):
    for _ in range(n):
        U, V = step_sim(U, V, f, k, Du, Dv)
    return U, V


def show_snapshots(f, k, Du, Dv, random=False):
    """Render t=0,100,200,500 in a single figure."""
    U, V = init_random() if random else init_grid()
    fig, axes = plt.subplots(1, len(SNAPSHOTS), figsize=(14, 4))
    fig.patch.set_facecolor("#1a1a1a")
    fig.suptitle(
        f"Gray-Scott snapshots  —  f={f:.4f}  k={k:.4f}  Du={Du:.3f}  Dv={Dv:.3f}",
        color="white", fontsize=10, y=1.01
    )

    current_step = 0
    for ax, t in zip(axes, SNAPSHOTS):
        steps_needed = t - current_step
        if steps_needed > 0:
            U, V = run_steps_batch(U, V, f, k, Du, Dv, steps_needed)
            current_step = t
        ax.imshow(V, cmap="gray", interpolation="bilinear", vmin=0, vmax=0.4)
        ax.set_title(f"t = {t}", color="white", fontsize=10, pad=6)
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)

    plt.tight_layout()
    plt.show()


def run_interactive():
    U_s    = [None]
    V_s    = [None]
    params = {"f": 0.055, "k": 0.062, "Du": Du, "Dv": Dv, "speed": STEPS}
    frame  = [0]
    paused = [False]

    def reset(random=False):
        U_s[0], V_s[0] = init_random() if random else init_grid()
        frame[0] = 0

    reset()


    fig = plt.figure(figsize=(11, 7))
    fig.patch.set_facecolor("#1a1a1a")

    ax_img = fig.add_axes([0.03, 0.07, 0.56, 0.88])
    ax_img.set_facecolor("black")
    ax_img.set_xticks([])
    ax_img.set_yticks([])
    for sp in ax_img.spines.values():
        sp.set_visible(False)

    im = ax_img.imshow(V_s[0], cmap="gray", interpolation="bilinear",
                       vmin=0, vmax=0.4, animated=True)
    info_txt = ax_img.set_title("step 0", color="#999999", fontsize=8, pad=4)


    SL, SW = 0.65, 0.28
    slider_defs = [
        ("f  (feed)", 0.010, 0.100, params["f"],     "f",     0.84, None),
        ("k  (kill)", 0.040, 0.075, params["k"],     "k",     0.74, None),
        ("Du",        0.050, 0.500, params["Du"],    "Du",    0.64, None),
        ("Dv",        0.010, 0.250, params["Dv"],    "Dv",    0.54, None),
        ("Speed",     1,     50,    params["speed"], "speed", 0.44, 1),
    ]
    sliders = {}
    for lbl, vmin, vmax, val, key, bot, vstep in slider_defs:
        ax_sl = fig.add_axes([SL, bot, SW, 0.05], facecolor="#2c2c2c")
        sl = Slider(ax_sl, lbl, vmin, vmax, valinit=val,
                    valstep=vstep, color="#cccccc", track_color="#444")
        sl.label.set_color("white");   sl.label.set_fontsize(9)
        sl.valtext.set_color("white"); sl.valtext.set_fontsize(9)
        sliders[key] = sl

    def on_slider(_):
        for key, sl in sliders.items():
            params[key] = sl.val

    for sl in sliders.values():
        sl.on_changed(on_slider)

    ax_radio = fig.add_axes([SL, 0.20, SW, 0.20], facecolor="#222222")
    radio = RadioButtons(ax_radio, list(PRESETS.keys()), activecolor="#cccccc")
    ax_radio.set_title("Presets", color="#aaaaaa", fontsize=9, pad=6)
    for lbl in radio.labels:
        lbl.set_color("white")
        lbl.set_fontsize(9)

    def on_preset(label):
        pf, pk = PRESETS[label]
        params["f"] = pf; sliders["f"].set_val(pf)
        params["k"] = pk; sliders["k"].set_val(pk)
        reset()

    radio.on_clicked(on_preset)

    def make_btn(left, bot, w, h, label):
        ax_b = fig.add_axes([left, bot, w, h], facecolor="#2c2c2c")
        btn  = Button(ax_b, label, color="#2c2c2c", hovercolor="#3c3c3c")
        btn.label.set_color("white")
        btn.label.set_fontsize(9)
        return btn

    half = (SW - 0.02) / 2
    btn_pause    = make_btn(SL,           0.13, half, 0.05, "Pause")
    btn_reset    = make_btn(SL+half+0.02, 0.13, half, 0.05, "Reset")
    btn_random   = make_btn(SL,           0.07, SW,   0.05, "Random seed")
    btn_snapshot = make_btn(SL,           0.01, SW,   0.05, "Snapshots  t=0,100,200,500")

    def on_pause(_):
        paused[0] = not paused[0]
        btn_pause.label.set_text("Resume" if paused[0] else "Pause")

    btn_pause.on_clicked(on_pause)
    btn_reset.on_clicked(lambda _: reset())
    btn_random.on_clicked(lambda _: reset(random=True))

    def on_snapshot(_):
        paused[0] = True
        btn_pause.label.set_text("Resume")
        show_snapshots(
            params["f"], params["k"], params["Du"], params["Dv"]
        )

    btn_snapshot.on_clicked(on_snapshot)

    def update(_):
        if not paused[0]:
            steps = int(params["speed"])
            for _ in range(steps):
                U_s[0], V_s[0] = step_sim(
                    U_s[0], V_s[0],
                    params["f"], params["k"], params["Du"], params["Dv"]
                )
            frame[0] += steps
        im.set_data(V_s[0])
        info_txt.set_text(
            f"f={params['f']:.4f}  k={params['k']:.4f}  "
            f"Du={params['Du']:.3f}  Dv={params['Dv']:.3f}  "
            f"speed={int(params['speed'])}x  step={frame[0]}"
        )
        return im, info_txt

    _ani = animation.FuncAnimation(fig, update, interval=30,
                                   blit=True, cache_frame_data=False)
    plt.show()


if __name__ == "__main__":
    run_interactive()