
#include <stdio.h>

void main()
{
    int i;
    for (i = 1; i <= 5; i++)
    {
        if (i % 2 == 0)
        {
            printf("number is even no:%d\n", i);
            i++;
        }
        printf("number is odd no:%d\n", i);
    }
}

