// Copyright 2026 XMOS LIMITED.
// This Software is subject to the terms of the XMOS Public Licence: Version 1.

#include <stdio.h>

#include "template.h"

void f(void)
{
    template_print_meaning_of_life();
    int x = template_get_meaning_of_life();
    printf("x = %d\n", x);
}

int main()
{
    f();
    return 0;
}
