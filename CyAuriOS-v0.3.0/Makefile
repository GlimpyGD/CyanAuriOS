ARCH := x86_64
BUILD := build
CC := x86_64-elf-gcc
LD := x86_64-elf-ld

CFLAGS := -ffreestanding -fno-stack-protector \
          -fno-pic -m64 -mno-red-zone \
          -Wall -Wextra -O2

ASFLAGS := -m64 -ffreestanding

OBJECTS := $(BUILD)/boot.o $(BUILD)/main.o

.PHONY: all clean

all: $(BUILD)/kernel.elf

$(BUILD):
mkdir -p $(BUILD)

$(BUILD)/boot.o: kernel/arch/x86_64/boot.s | $(BUILD)
$(CC) $(ASFLAGS) -c $< -o $@

$(BUILD)/main.o: kernel/main.c | $(BUILD)
$(CC) $(CFLAGS) -c $< -o $@

$(BUILD)/kernel.elf: $(OBJECTS)
$(LD) -T linker/linker.ld -nostdlib -o $@ $(OBJECTS)

clean:
rm -rf $(BUILD)
