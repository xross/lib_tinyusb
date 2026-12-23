// Copyright 2026 XMOS LIMITED.
// This Software is subject to the terms of the XMOS Public Licence: Version 1.

#include <stdio.h>
#include <assert.h>

#include "template.h"

int main()
{
    int mol = template_get_meaning_of_life();

    assert(mol == TEMPLATE_MEANING_OF_LIFE);

    printf("PASS\n");
    return 0;
}
