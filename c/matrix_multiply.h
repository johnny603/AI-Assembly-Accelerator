#ifndef MATRIX_MULTIPLY_H
#define MATRIX_MULTIPLY_H

#include <stddef.h>

/*
 * Multiply row-major double matrices A(rows_a × cols_a) and
 * B(cols_a × cols_b) into caller-owned C(rows_a × cols_b).
 * Return 0 on success, -1 for a required null pointer, or -2 on size overflow.
 */
int matrix_multiply_c(const double *a, const double *b, double *c,
                      size_t rows_a, size_t cols_a, size_t cols_b);
int matrix_multiply_asm(const double *a, const double *b, double *c,
                        size_t rows_a, size_t cols_a, size_t cols_b);

#endif
