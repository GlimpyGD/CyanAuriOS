#include <stdint.h>

volatile uint16_t *vga_buffer = (uint16_t *)0xB8000;

void kernel_main(void)
{
    const char *message = "CyAuriOS - Independent Kernel";
    const char *status = "Kernel foundation initialized!";

    for (int i = 0; i < 80 * 25; i++)
        vga_buffer[i] = (uint16_t)0x0720;

    for (int i = 0; message[i] != '\0'; i++)
        vga_buffer[i] = (uint16_t)(0x0B00 | message[i]);

    for (int i = 0; status[i] != '\0'; i++)
        vga_buffer[160 + i] = (uint16_t)(0x0A00 | status[i]);

    for (;;)
        __asm__ volatile ("hlt");
}
