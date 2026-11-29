#include <stdio.h>
#include <string.h>

int main(void)
{
    char text[] = "Hello";

    printf("Text: %s\n", text);
    printf("sizeof(text): %zu\n", sizeof(text));   /* 6: 5 символов + '\0' */
    printf("strlen(text): %zu\n", strlen(text));   /* 5: до '\0', сам '\0' не считается */

    for (size_t i = 0; i < strlen(text); ++i) {
        unsigned char byte = (unsigned char)text[i];
        printf("%c -> %u -> 0x%02X\n", text[i], byte, byte);
    }
    return 0;
}
