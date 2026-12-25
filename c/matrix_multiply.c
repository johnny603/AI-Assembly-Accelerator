
#include "matrix_multiply.h"

#include <stdint.h>

static int valid_element_count(size_t rows, size_t columns)
{
    if (columns != 0 && rows > SIZE_MAX / columns)
        return 0;
    return rows * columns <= SIZE_MAX / sizeof(double);
}

int matrix_multiply_c(const double *a, const double *b, double *c,
                      size_t rows_a, size_t cols_a, size_t cols_b)
{
    if (!valid_element_count(rows_a, cols_a) ||
        !valid_element_count(cols_a, cols_b) ||
        !valid_element_count(rows_a, cols_b))
        return -2;
    if ((rows_a != 0 && cols_a != 0 && a == NULL) ||
        (cols_a != 0 && cols_b != 0 && b == NULL) ||
        (rows_a != 0 && cols_b != 0 && c == NULL))
        return -1;

    for (size_t row = 0; row < rows_a; ++row) {
        for (size_t column = 0; column < cols_b; ++column) {
            double total = 0.0;
            for (size_t index = 0; index < cols_a; ++index)
                total += a[row * cols_a + index] *
                         b[index * cols_b + column];
            c[row * cols_b + column] = total;
        }
    }
    return 0;
}
