import numpy as np
import matplotlib.pyplot as plt
import imageio.v2 as imageio  
import os
import shutil  


def chaos_game(vertices, num_points=100000, skip=10, prob=None):
    vertices = np.asarray(vertices, dtype=float)
    k = len(vertices)
    if prob is None:
        prob = np.ones(k) / k
    prob = np.asarray(prob, dtype=float)

    x = vertices.mean(axis=0) + (np.random.rand(2) - 0.5) * 1e-3
    points = []

    for i in range(num_points + skip):
        idx = np.random.choice(k, p=prob)
        x = (x + vertices[idx]) / 2.0
        if i >= skip:
            points.append(x.copy())
    return np.asarray(points)


def save_static(points, outpath="sierpinski.png", dpi=300, point_size=0.1):
    plt.figure(figsize=(6, 6))
    plt.scatter(points[:, 0], points[:, 1], s=point_size, marker='.', linewidths=0, rasterized=True)
    plt.axis('off')
    plt.gca().set_aspect('equal', adjustable='box')
    plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
    plt.savefig(outpath, dpi=dpi, bbox_inches='tight', pad_inches=0)
    plt.close()
    print(f"Saved static image to {outpath}")


def save_gif(points, outpath="sierpinski.gif", frames=60, points_per_frame=2000, tmp_dir=".chaos_tmp"):
    os.makedirs(tmp_dir, exist_ok=True)
    imgs = []
    total = len(points)
    x_range = points[:, 0].max() - points[:, 0].min()
    y_range = points[:, 1].max() - points[:, 1].min()
    xlims = (points[:, 0].min() - x_range * 0.01, points[:, 0].max() + x_range * 0.01)
    ylims = (points[:, 1].min() - y_range * 0.01, points[:, 1].max() + y_range * 0.01)
    # ---------------------------------------------------------

    print(f"Generating {frames} frames for animation...")
    for f in range(frames):
        upto = min(total, (f + 1) * points_per_frame)
        subset = points[:upto]
        
        fig, ax = plt.subplots(figsize=(6, 6))
        ax.scatter(subset[:, 0], subset[:, 1], s=0.3, marker='.', linewidths=0)
        ax.axis('off')
        ax.set_aspect('equal')
        
        ax.set_xlim(xlims)
        ax.set_ylim(ylims)
        
        plt.subplots_adjust(left=0, right=1, top=1, bottom=0)
        tmpfile = os.path.join(tmp_dir, f"frame_{f:03d}.png")
        plt.savefig(tmpfile, dpi=150, bbox_inches='tight', pad_inches=0)
        plt.close()
        imgs.append(imageio.imread(tmpfile))

    print(f"Saving animation to {outpath}...")
    imageio.mimsave(outpath, imgs, fps=20)
    print(f"Saved animation to {outpath}")
    
    try:
        shutil.rmtree(tmp_dir)
        print(f"Cleaned up temporary directory: {tmp_dir}")
    except OSError as e:
        print(f"Error cleaning up {tmp_dir}: {e}")


def main():
    vertices = np.array([[0, 0], [1, 0], [0.5, np.sqrt(3) / 2]])
    num_points = 200000
    skip = 10

    points = chaos_game(vertices, num_points=num_points, skip=skip)
    save_static(points, outpath="sierpinski.png", dpi=300, point_size=0.2)

    gif_points = points[:100000] 
    save_gif(gif_points, outpath="sierpinski.gif", frames=80, points_per_frame=1250)


if __name__ == '__main__':
    main()