# Question 2.2 - Lentle Moloi
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener
register_heif_opener()


FILENAME = "photo.heic"  
MAX_WIDTH = 400          
K = 40                   # number of singular values kept in parts (d) and (e)


# ---------------------------------------------------------------
# (a)-(b) Load the photo and convert it to a matrix A
# ---------------------------------------------------------------
img = Image.open(FILENAME)
img = ImageOps.exif_transpose(img)   # fix phone photos that load sideways
img = img.convert("L")               # "L" = grayscale (black and white)

# Shrink the image (keeping its proportions) so the SVD is fast
if img.width > MAX_WIDTH:
    new_height = round(img.height * MAX_WIDTH / img.width)
    img = img.resize((MAX_WIDTH, new_height))

A = np.array(img, dtype=float)       # each entry is a pixel value from 0 to 255
m, n = A.shape
print("(b) Size of A:", m, "x", n)
print("    Numbers needed to store A entry by entry: mn =", m * n)


# ---------------------------------------------------------------
# (reduced) SVD of A
# ---------------------------------------------------------------
U, S, VT = np.linalg.svd(A, full_matrices=False)
r = np.linalg.matrix_rank(A)
print("    Rank of A: r =", r)


def rank_k_approximation(k):
    """A_k = sigma_1 u_1 v_1^T + ... + sigma_k u_k v_k^T"""
    Ak = U[:, :k] @ np.diag(S[:k]) @ VT[:k, :]
    return np.clip(Ak, 0, 255)       # keep pixel values in the range 0-255


def storage(k):
    """Numbers needed to store A_k: k(m + n + 1)"""
    return k * (m + n + 1)


def show(ax, M, title):
    ax.imshow(M, cmap="gray", vmin=0, vmax=255)
    ax.set_title(title)
    ax.axis("off")


# ---------------------------------------------------------------
# (c) Rank 1 approximation A_1 = sigma_1 u_1 v_1^T
# ---------------------------------------------------------------
A1 = rank_k_approximation(1)
print("\n(c) Largest singular value: sigma_1 =", round(S[0], 4))

fig, ax = plt.subplots(figsize=(4, 5))
show(ax, A1, "Rank 1 approximation $A_1$")
plt.tight_layout()
plt.savefig("part_c_rank1.png", dpi=150)
plt.show()


# ---------------------------------------------------------------
# (d) Experiment with how many singular values to keep
# ---------------------------------------------------------------
# Plot of the singular values (log scale): they drop off quickly
fig, ax = plt.subplots(figsize=(6, 4))
ax.semilogy(np.arange(1, len(S) + 1), S, ".-")
ax.axvline(K, color="red", linestyle="--", label=f"k = {K}")
ax.set_xlabel("i")
ax.set_ylabel(r"$\sigma_i$ (log scale)")
ax.set_title("Singular values of A")
ax.legend()
plt.tight_layout()
plt.savefig("part_d_singular_values.png", dpi=150)
plt.show()

# Compare several choices of k
k_values = [1, 5, 10, 20, 40, 80]
k_values = [k for k in k_values if k <= r]

print("\n(d) Comparing different k:")
print("   k   relative error   numbers stored   % of original   compression")
total = np.sum(S**2)
for k in k_values:
    rel_error = np.sqrt(np.sum(S[k:]**2) / total)    # ||A - A_k||_F / ||A||_F
    stored = storage(k)
    print(f"{k:4d}   {rel_error:12.4f}   {stored:14d}   {100 * stored / (m * n):12.1f}%"
          f"   {100 * (1 - stored / (m * n)):9.1f}%")

fig, axes = plt.subplots(2, 3, figsize=(10, 8))
for ax, k in zip(axes.flat, k_values):
    show(ax, rank_k_approximation(k), f"k = {k}")
plt.tight_layout()
plt.savefig("part_d_comparison.png", dpi=150)
plt.show()

# Chosen k: list the singular values used and the compression ratio
print(f"\n    Chosen k = {K}")
print("    Singular values used (sigma_1 to sigma_k):")
print(np.round(S[:K], 2))

stored = storage(K)
print(f"\n    Storage for A_k: k(m + n + 1) = {K}({m} + {n} + 1) = {stored}")
print(f"    Storage for A:   mn = {m} x {n} = {m * n}")
print(f"    A_k uses {100 * stored / (m * n):.1f}% of the original storage,"
      f" a compression of {100 * (1 - stored / (m * n)):.1f}%")
print(f"    Compression ratio mn / k(m + n + 1) = {m * n / stored:.2f}")
print(f"    (Break-even: compression only saves space when k < mn/(m + n + 1)"
      f" = {m * n / (m + n + 1):.1f})")


# ---------------------------------------------------------------
# (e) Original and A_k side by side
# ---------------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(9, 6))
show(axes[0], A, "Original")
show(axes[1], rank_k_approximation(K), f"Rank {K} approximation $A_{{{K}}}$")
plt.tight_layout()
plt.savefig("part_e_side_by_side.png", dpi=150)
plt.show()