"""Draw the four-runner example in track and neighbor-gap coordinates."""
from fractions import Fraction as F
from math import cos, pi, sin
from pathlib import Path
import sys

import matplotlib as mpl
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

ROOT = Path(__file__).resolve().parent
INK = '#192d42'
LIGHT = '#657783'
TEAL = '#006c65'
LINE = '#9aabb4'
PALE = '#deefea'
BG = '#faf9f5'
SPEEDS = (0, 1, 4, 8)
N = len(SPEEDS)
WITNESSES = (F(1, 12), F(1, 4), F(5, 16))


def position(phase, radius=1):
    angle = 2*pi*phase
    return radius*sin(angle), radius*cos(angle)


def two_gaps(phases, speed):
    own = phases[speed]
    others = [x for v, x in phases.items() if v != speed]
    return min((x-own) % 1 for x in others), min((own-x) % 1 for x in others)


def draw_track(ax, t):
    phases = {v: v*t % 1 for v in SPEEDS}
    ax.set(xlim=(-1.55, 1.55), ylim=(-1.88, 1.78), aspect='equal')
    ax.axis('off')
    ax.add_patch(Circle((0, 0), 1, fill=False, edgecolor=LINE, linewidth=2))
    ax.text(0, 1.62, f't = {t}', ha='center', weight='bold', color=INK, size=15)
    safe = {}
    for p in sorted(set(phases.values())):
        group = [s for s in SPEEDS if phases[s] == p]
        v = group[0]
        gaps = two_gaps(phases, v)
        qualifies = min(gaps) >= F(1, N)
        if qualifies:
            safe[v] = gaps
        color = TEAL if qualifies else LIGHT
        ax.scatter(*position(p), s=76, color=color, zorder=3,
                   edgecolor=BG, linewidth=1.25)
        x, y = position(p, 1.29)
        if t == F(1,12) and p == 0:
            x -= .12
        if t == F(5,16) and p == F(1,4):
            y += .08
        ax.text(x, y, ', '.join(map(str, group)), ha='center', va='center',
                color=color, fontsize=13, weight='bold' if qualifies else 'normal')
    label = 'Speeds ' if len(safe) > 1 else 'Speed '
    verb = ' qualify' if len(safe) > 1 else ' qualifies'
    ax.text(0, -1.72, label+' and '.join(map(str, sorted(safe)))+verb,
            size=11, color=TEAL, ha='center', weight='bold')
    return safe


def main():
    mpl.rcParams.update({'font.family': 'DejaVu Sans', 'svg.fonttype': 'none',
                         'svg.hashsalt': 'gap-regions-01'})
    fig = plt.figure(figsize=(13.1, 5.75), facecolor=BG)
    fig.text(.045, .92, 'How four runners each get a turn', color=INK,
             fontsize=26, weight='bold')
    fig.text(.045, .854, 'Speeds 0, 1, 4 and 8 on a unit track. Each runner needs a quarter lap on both sides.',
             color=LIGHT, fontsize=14)
    fig.text(.045, .734, 'Three instants on the track', color=INK, fontsize=17, weight='bold')
    fig.text(.594, .734, 'The same instants as pairs of gaps', color=INK, fontsize=17, weight='bold')
    safe = {}
    for i, t in enumerate(WITNESSES):
        ax = fig.add_axes([.038+i*.177, .23, .176, .455], facecolor=BG)
        safe.update(draw_track(ax, t))
    fig.text(.045, .181, 'Numbers identify speeds. Teal marks a qualifying runner.',
             color=LIGHT, fontsize=11)
    fig.text(.045, .134, 'At 1/4, three runners share the top of the track.',
             color=LIGHT, fontsize=11)
    ax = fig.add_axes([.585, .17, .365, .505], facecolor=BG)
    ax.set(xlim=(-.015, 1.025), ylim=(-.015, 1.025), aspect='equal')
    ax.spines[['top', 'right']].set_visible(False)
    for spine in ax.spines.values():
        spine.set_color(LINE)
    ax.add_patch(Polygon([(0,0),(1,0),(0,1)], closed=True,
                         facecolor='#f1f2ee', edgecolor=LINE, linewidth=1.3))
    ax.add_patch(Polygon([(.25,.25),(.75,.25),(.25,.75)], closed=True,
                         facecolor=PALE, edgecolor=TEAL, linewidth=1.5))
    for point, offset in {0:(-46,7), 1:(5,6), 4:(-17,-17), 8:(10,15)}.items():
        x,y = map(float, safe[point])
        ax.scatter(x,y,s=55,color=TEAL, edgecolor='white', linewidth=.9, zorder=3)
        ax.annotate(f'Speed {point}', (x,y), xytext=offset, textcoords='offset points',
                    fontsize=10, color=INK, arrowprops={'arrowstyle':'-', 'color':LINE,
                    'lw':.8, 'shrinkA':1, 'shrinkB':4}, zorder=4)
    ticks = [0,.25,.5,.75,1]
    labels = ['0','¼','½','¾','1']
    ax.set_xticks(ticks,labels)
    ax.set_yticks(ticks,labels)
    ax.tick_params(colors=LIGHT, labelsize=10, length=3)
    ax.set_xlabel('Clockwise gap  (laps)', fontsize=11, color=INK, labelpad=5)
    ax.set_ylabel('Counterclockwise gap  (laps)', fontsize=11, color=INK, labelpad=5)
    fig.text(.595, .048, 'Green triangle and its edges qualify. Each dot is one runner.',
             color=TEAL, fontsize=10.5)
    fig.savefig(ROOT/'gap-regions.svg', format='svg', metadata={'Date': None})
    if len(sys.argv) > 1:
        fig.savefig(sys.argv[1], dpi=165, bbox_inches='tight', pad_inches=.25)
    plt.close(fig)


if __name__ == '__main__':
    main()
