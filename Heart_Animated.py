import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.animation import PillowWriter  

def heart_curve(k=100, num_points=1000):
    x = np.linspace(-3, 3, num_points)
    ripple_base = np.sqrt(np.clip(3 - x**2, 0, None))
    y = np.abs(x) ** (2/3) + 0.9 * np.sin(k * x) * ripple_base
    return x, y

if __name__ == "__main__":
    k0 = 100  
    x, y = heart_curve(k=k0)

    fig, ax = plt.subplots(figsize=(6, 6))
    fig.patch.set_facecolor("#2f2f2f")
    ax.set_facecolor("#3a3a3a")

    line, = ax.plot(x, y, color="hotpink", linewidth=2)

    ax.grid(True, alpha=0.35, color="#555555")

    ax.set_title("Heart Curve", color="white", fontsize=14, pad=20)
    ax.set_aspect("equal", adjustable="box")

    ax.tick_params(left=False, bottom=False, labelleft=False, labelbottom=False)
    for spine in ax.spines.values():
        spine.set_visible(False)

    eq_template = r'$y = |x|^{{2/3}} + 0.9\,\sin(kx)\sqrt{{3 - x^2}},\quad k = {k}$'
    eq_text = fig.text(0.5, 0.02, eq_template.format(k=k0), color="hotpink",
                       ha="center", va="bottom", fontsize=9)  

    k_start, k_end = 0, 100
    def update(frame):
        k = k_start + frame
        _, y_new = heart_curve(k=k)
        line.set_ydata(y_new)
        eq_text.set_text(eq_template.format(k=k))
        return line, eq_text

    anim = FuncAnimation(
        fig,
        update,
        frames=(k_end - k_start + 1),
        interval=120,  
        blit=False,    
        repeat=True
    )

    plt.tight_layout(rect=[0, 0.06, 1, 1])
    # Save slow GIF
    writer = PillowWriter(fps=8)
    anim.save("heart_curve.gif", writer=writer, dpi=150)
    plt.show()
