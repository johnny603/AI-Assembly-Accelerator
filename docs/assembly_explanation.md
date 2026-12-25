# Assembly interface and register notes

`assembly/matrix_multiply.asm` is GNU assembler source for the Linux System V
AMD64 ABI. Arguments arrive as `A` in `rdi`, `B` in `rsi`, output `C` in `rdx`,
`rows_a` in `rcx`, `cols_a` in `r8`, and `cols_b` in `r9`. All pointers refer to
row-major arrays of IEEE-754 doubles.

The routine validates dimension-product and byte-count overflow before
accessing buffers, then computes each output dot product with scalar SSE2:
`xmm0` holds the sum and `xmm1`/`xmm2` hold the loaded values. `r12`-`r14` keep
the matrix pointers, `r15` keeps `rows_a`, `rbx` keeps `cols_a`, and `r10` and
`r9` are row and column counters. Used callee-saved registers are pushed and
restored. Status codes are `0` success, `-1` required null pointer, and `-2`
size overflow. Raw callers must provide buffers large enough for the declared
dimensions.

Build the source with GNU `as` through GCC's assembler driver:

```sh
make
objdump -d build/matrix_multiply_asm.o
```
