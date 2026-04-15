import matplotlib
matplotlib.use('TkAgg')   # TkAgg or 'QtAgg'

import numpy as np
import matplotlib.pyplot as plt


def visualize_ucell_subplots(ucell, repeat_y_for_1d=20, cmap='viridis'):
    nz, ny, nx = ucell.shape
    print(f"ucell shape = (Z={nz}, Y={ny}, X={nx})")

    # Create one figure with nz subplots
    fig, axes = plt.subplots(nz, 1, figsize=(8, 3 * nz), squeeze=False)
    axes = axes.ravel()

    for z in range(nz):
        layer = ucell[z]

        if ny == 1:
            layer_to_show = np.repeat(layer, repeat_y_for_1d, axis=0)
            ylabel = f'Y (repeated {repeat_y_for_1d}x for display)'
        else:
            layer_to_show = layer
            ylabel = 'Y'

        nrows, ncols = layer_to_show.shape
        ax = axes[z]

        im = ax.imshow(layer_to_show, aspect='auto', interpolation='nearest', cmap=cmap)

        cbar = fig.colorbar(im, ax=ax)
        cbar.set_label('Refractive index')

        ax.set_title(f'Layer z={z}')
        ax.set_xlabel('X')
        ax.set_ylabel(ylabel)

        ax.set_xticks(np.arange(ncols))
        ax.set_yticks(np.arange(nrows))

        ax.set_xticklabels(np.arange(ncols))
        if ny == 1:
            ax.set_yticklabels([])
        else:
            ax.set_yticklabels(np.arange(nrows))

        # Cell boundaries
        ax.set_xticks(np.arange(-0.5, ncols, 1), minor=True)
        ax.set_yticks(np.arange(-0.5, nrows, 1), minor=True)
        ax.grid(which='minor', color='white', linestyle='-', linewidth=1)
        ax.tick_params(which='minor', bottom=False, left=False)

    plt.tight_layout()
    plt.show()


# -------------------------
# Example 1: 1D ucell
# -------------------------
ucell_1d_m = np.array([
    [[0, 1, 0, 1, 1, 0, 1, 0, 1, 1]],
    [[1, 1, 1, 1, 1, 0, 1, 0, 1, 0]],
    [[0, 0, 0, 0, 0, 0, 1, 0, 1, 1]],
]) * 4 + 1

visualize_ucell_subplots(ucell_1d_m)


# -------------------------
# Example 2: 2D ucell
# -------------------------
ucell_2d_m = np.array([
    [
        [0, 1, 0, 1, 1, 0, 1, 0, 1, 1],
        [1, 1, 1, 1, 1, 1, 1, 0, 1, 1],
    ],
    [
        [1, 1, 0, 1, 1, 0, 1, 0, 2, 1],
        [0, 1, 1, 1, 2, 4, 1, 0, 1, 1],
    ],
    [
        [0, 1, 0, 1, 1, 0, 1, 0, 1, 1],
        [1, 1, 1, 2, 0, 1, 2, 0, 1, 1],
    ],
    [
        [0, 1, 0, 1, 1, 1, 1, 0, 1, 1],
        [0, 1, 3, 1, 1, 1, 1, 1, 1, 1],
    ],
]) * 4 + 1

visualize_ucell_subplots(ucell_2d_m)
