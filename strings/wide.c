#include <stdio.h>
#include <wchar.h>

int main(void)
{
    wchar_t wide[] = L"Hello";
    wchar_t wide_ru[] = L"Привет";

    printf("sizeof(wchar_t) = %zu\n", sizeof(wchar_t));
    printf("Hello : sizeof = %zu, wcslen = %zu\n", sizeof(wide), wcslen(wide));
    printf("Привет: sizeof = %zu, wcslen = %zu\n", sizeof(wide_ru), wcslen(wide_ru));
    return 0;
}
