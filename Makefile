CC ?= gcc
CFLAGS ?= -O2 -Wall -Wextra -Wpedantic
BUILD_DIR := build
LIBRARY := $(BUILD_DIR)/libmatrix.so

.PHONY: all clean test run benchmark

all: $(LIBRARY)

$(BUILD_DIR):
	mkdir -p $@

$(BUILD_DIR)/matrix_multiply.o: c/matrix_multiply.c c/matrix_multiply.h | $(BUILD_DIR)
	$(CC) $(CFLAGS) -std=c11 -fPIC -Ic -c $< -o $@

$(BUILD_DIR)/matrix_multiply_asm.o: assembly/matrix_multiply.asm | $(BUILD_DIR)
	$(CC) -x assembler-with-cpp -fPIC -c $< -o $@

$(LIBRARY): $(BUILD_DIR)/matrix_multiply.o $(BUILD_DIR)/matrix_multiply_asm.o
	$(CC) -shared $^ -o $@

test: all
	python3 -m unittest discover -s tests -v

run: all
	python3 -m src.main

benchmark: all
	python3 -m benchmarks.benchmark_runner

clean:
	rm -rf $(BUILD_DIR)
