#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>

#define RANDOM_DIGITS 100000

static const char *first_name = "Artiom";
static const char *last_name  = "Utsyn";
static const char *middle_name = "Vladimirovich";

int main(void)
{
    char source[256];
    snprintf(source, sizeof(source), "%s%s%s", first_name, last_name, middle_name);

    /* контрольная последовательность: десятичные коды ASCII-байтов подряд */
    char control[1024];
    control[0] = '\0';
    for (size_t i = 0; source[i] != '\0'; ++i) {
        char part[8];
        snprintf(part, sizeof(part), "%u", (unsigned)(unsigned char)source[i]);
        strcat(control, part);
    }

    srand((unsigned)time(NULL));

    size_t middle = RANDOM_DIGITS / 2;
    for (size_t i = 0; i <= RANDOM_DIGITS; ++i) {
        if (i == 0 || i == middle || i == RANDOM_DIGITS)
            fputs(control, stdout);
        if (i < RANDOM_DIGITS)
            putchar('0' + rand() % 10);
    }
    return 0;
}
