#include <stdio.h>

int main()
{
    int i, n = 5, j = 0;

    printf("Enter a number: ");
    scanf("%d", &i);

    while (i > 0 && j < n){
        if (i % 2 == 0)
            printf("%d is an even number\n", i);
        else
            printf("%d is an odd number\n", i);

        i++;
        j++;
    }
    
    return 0;
}

