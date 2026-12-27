"""示例，数据为演示用。运行：python example.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent / "skills/lab-plot-style/scripts"))
import numpy as np
import lab_style as ls

fig, (a, b) = ls.new_fig(ncols=2, width=140, height=75)
x = np.linspace(0, 10, 200)
y = 3000 + 2000 * np.sin(x / 2)
ls.band(a, 5200, 5700)
ls.line(a, x, y, label="Theory")
ls.ring(a, x[4::8], y[4::8], label="Simulation")
a.set(xlabel="Time (s)", ylabel="Frequency (Hz)", xlim=(0, 10), ylim=(0, 6000))
ls.legend_top(a, ncol=1)

t = np.linspace(0, 1, 30)
for i, k in enumerate((0.4, 0.7, 1.0)):
    ls.group(b, 0.1 + k * t, 500 + 5000 * t ** (0.5 + k), i, label=f"Case {'ABC'[i]}")
b.set(xlabel="Imaginary wavenumber", ylabel="Frequency (Hz)",
      xlim=(0, 1.25), ylim=(0, 6000), xticks=np.arange(0, 1.26, 0.25))
ls.legend_top(b)
ls.save(fig, "example")
