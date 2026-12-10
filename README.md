# QR Algorithm and SVD Image Compression

Project report for MATH 307-101 Applied Linear Algebra, Winter Term 1 (Sep–Dec 2026).

**Authors:** Hakim Rashid, Shan Richards, Lentle Moloi, Dotun Ale

## Credits

| Question | Topic | Author |
|----------|-------|--------|
| 1.1 | QR algorithm without convergence | Shan Richards |
| 1.2 | QR algorithm with a shift | Shan Richards |
| 1.3 | QR factorization of matrix powers | Shan Richards |
| 1.4 | Householder reflections and Hessenberg form | Dotun Ale |
| 1.5 | Practical QR algorithm | Hakim Rashid |
| 2.1 | Outer product form of the SVD | Hakim Rashid |
| 2.2 | Digital image compression | Lentle Moloi |

The report has two parts:

1. **QR algorithm:** when it fails to converge, how shifts help, Householder reflections, Hessenberg form and the "practical" QR algorithm.
2. **Image compression:** the outer product form of the SVD, and low-rank approximation of a grayscale photo.

## Layout

```
.
├── README.md
├── requirements.txt              Python packages
└── report/                       Everything needed to build the PDF
    ├── main.tex                  Preamble, title block and section order
    ├── sections/
    │   ├── 1-1-qr-without-convergence.tex
    │   ├── 1-2-qr-with-shift.tex
    │   ├── 1-3-qr-of-matrix-powers.tex
    │   ├── 1-4-householder-reflections.tex
    │   ├── 1-5-practical-qr-algorithm.tex
    │   ├── 2-1-outer-product-svd.tex
    │   └── 2-2-image-compression.tex
    ├── figures/                  Source photo and the images used in the report
    └── code/
        ├── qr_shift.ipynb        Shifted QR algorithm (Section 1.2)
        └── svd_compression.py    SVD image compression (Section 2.2)
```

## Building the PDF

With a TeX distribution (TeX Live or MiKTeX) installed:

```sh
cd report
latexmk -pdf main.tex
```

On Overleaf, upload the contents of `report/` so that `main.tex` is at the top level of the project.

The date under the title is `\today`, so it changes with the day you build.

## Running the code

Install the packages from the repository root:

```sh
pip install -r requirements.txt
```

**Image compression.** The script reads `photo.heic` from the current folder and writes its plots there, so run it from `report/figures`:

```sh
cd report/figures
python ../code/svd_compression.py
```

This overwrites the four `part_*.png` images used in the report. Close each plot window to continue to the next step.

**Shifted QR algorithm.** Open `report/code/qr_shift.ipynb` in Jupyter or VS Code and run all cells. `figures/qr_shift_output.png` is a screenshot of this notebook, so it does not update automatically.

## Editing notes

- Section 2.2 prints `code/svd_compression.py` directly into the report, so changes to the script appear in the PDF.
- The numbers in Section 2.2 (matrix size, errors, singular values) are typed into the LaTeX. If you change the photo or the script settings, update them from the script's output.
