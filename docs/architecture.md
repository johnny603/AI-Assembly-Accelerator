# Architecture

The project separates the validated matrix model and multiplication dispatch
(`src/model`) from console formatting (`src/view`). Controllers coordinate
operations without embedding arithmetic or rendering logic. The Python
reference lives in `python/matrix_multiply.py`; the C and System V AMD64
Assembly implementations share the flat row-major `double` interface declared
in `c/matrix_multiply.h`. `ctypes` connects the MVC model to the compiled
library without putting native details in the views.

`Matrix` stores explicit row and column counts as well as immutable values, so
zero-row shapes are representable. `MatrixValidator` checks shape, finite
real-valued elements, and multiplication compatibility.
