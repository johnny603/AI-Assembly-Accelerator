
/*
 * System V AMD64 ABI:
 *   rdi=A, rsi=B, rdx=C, rcx=rows_a, r8=cols_a, r9=cols_b
 * All matrices are row-major arrays of doubles. Returns 0 on success,
 * -1 for a required null pointer, or -2 if a byte size would overflow.
 * Callee-saved registers rbx and r12-r15 are preserved.
 */
    .text
    .globl matrix_multiply_asm
    .type matrix_multiply_asm, @function
matrix_multiply_asm:
    pushq %rbx
    pushq %r12
    pushq %r13
    pushq %r14
    pushq %r15

    movq %rdi, %r12
    movq %rsi, %r13
    movq %rdx, %r14
    movq %rcx, %r15
    movq %r8, %rbx
    movq %r9, %r11

    /* Check every element count and its byte-size multiplication. */
    movq %r15, %rax
    mulq %rbx
    testq %rdx, %rdx
    jne .Loverflow
    movabsq $0x1fffffffffffffff, %rcx
    cmpq %rcx, %rax
    ja .Loverflow

    movq %rbx, %rax
    mulq %r11
    testq %rdx, %rdx
    jne .Loverflow
    movabsq $0x1fffffffffffffff, %rcx
    cmpq %rcx, %rax
    ja .Loverflow

    movq %r15, %rax
    mulq %r11
    testq %rdx, %rdx
    jne .Loverflow
    movabsq $0x1fffffffffffffff, %rcx
    cmpq %rcx, %rax
    ja .Loverflow

    testq %r15, %r15
    jz .Lcheck_b
    testq %rbx, %rbx
    jz .Lcheck_b
    testq %r12, %r12
    jz .Lnull_pointer
.Lcheck_b:
    testq %rbx, %rbx
    jz .Lcheck_c
    testq %r11, %r11
    jz .Lcheck_c
    testq %r13, %r13
    jz .Lnull_pointer
.Lcheck_c:
    testq %r15, %r15
    jz .Lcompute
    testq %r11, %r11
    jz .Lcompute
    testq %r14, %r14
    jz .Lnull_pointer

    /* xmm0 accumulates each dot product; xmm1/xmm2 hold its operands. */
    xorl %r10d, %r10d
.Lrow:
    cmpq %r15, %r10
    jae .Lsuccess
    xorl %r9d, %r9d
.Lcolumn:
    cmpq %r11, %r9
    jae .Lnext_row
    xorpd %xmm0, %xmm0
    xorl %eax, %eax
.Linner:
    cmpq %rbx, %rax
    jae .Lstore
    movq %r10, %rcx
    imulq %rbx, %rcx
    addq %rax, %rcx
    movsd (%r12,%rcx,8), %xmm1
    movq %rax, %rdx
    imulq %r11, %rdx
    addq %r9, %rdx
    movsd (%r13,%rdx,8), %xmm2
    mulsd %xmm2, %xmm1
    addsd %xmm1, %xmm0
    incq %rax
    jmp .Linner
.Lstore:
    movq %r10, %rcx
    imulq %r11, %rcx
    addq %r9, %rcx
    movsd %xmm0, (%r14,%rcx,8)
    incq %r9
    jmp .Lcolumn
.Lnext_row:
    incq %r10
    jmp .Lrow

.Lcompute:
.Lsuccess:
    xorl %eax, %eax
    jmp .Lreturn
.Lnull_pointer:
    movl $-1, %eax
    jmp .Lreturn
.Loverflow:
    movl $-2, %eax
.Lreturn:
    popq %r15
    popq %r14
    popq %r13
    popq %r12
    popq %rbx
    ret
    .size matrix_multiply_asm, .-matrix_multiply_asm
    .section .note.GNU-stack,"",@progbits
