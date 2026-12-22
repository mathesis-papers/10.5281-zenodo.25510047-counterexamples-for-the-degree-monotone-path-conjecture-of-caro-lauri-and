Build note.tex with Tectonic 0.17.0 using 'tectonic note.tex' or run 'pdflatex note.tex' twice.

Run 'python3 verify.py' with assertions enabled to check the 49-vertex example. The script verifies connectivity and strict degree changes on edges. Dynamic programming in increasing degree order computes the exact path order. It enumerates all 89 increasing positive eight-tuples of sum 49. The last part is at most 49 - (1 + ... + 7) = 21 and is determined by the first seven.

Run 'python3 family.py' for the numerical checks of Theorem 1 through r = 16. The conditions imply m < r. For each admissible triple the script checks the matching and independently minimizes the square sum by choosing the next smallest part and recursing on the remaining sum. The general construction and Corollaries 2 and 3 have written proofs.

The Lean declaration result at https://github.com/the-omega-institute/trureturing/blob/27dcfdaed99ed217bed4503a649deb9497d0148b/D5/S3/Combinatorics/Graph/DegreeMonotone/CaroDegreeMonotoneExtremalRefutation.lean negates both universal equalities via the order-49 graph, a path bound of eight and the two exact benchmark scores.

Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0. https://creativecommons.org/licenses/by/4.0/
