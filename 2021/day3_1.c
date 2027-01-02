#include <stdio.h>
#include <string.h>
#include <math.h>

int decimal_number(char binary[]) {
    int number = 0;
    int counter = (int)strlen(binary) - 1;
    for (int i = 0; binary[i] != '\0'; i++) {
        if (binary[i] == '1') {
            number += (int)pow(2, counter);
        }
        counter--;
    }
    return number;
}

int main(void) {
    FILE *f = fopen("day3.txt", "r");
    if (f == NULL) {
        printf("Error: There is no 'day3.txt' file\n");
        return 1;
    }

    int zero_bits[12] = {0};
    int one_bits[12] = {0};
    char value[13];

    while (fscanf(f, "%13s", value) == 1) {
        for (int i = 0; i < 12 && value[i] != '\0'; i++) {
            if (value[i] == '0') {
                zero_bits[i] += 1;
            } else if (value[i] == '1') {
                one_bits[i] += 1;
            }
        }
    }

    char gamma_rate[13] = "";
    char epsilon_rate[13] = "";

    for (int j = 0; j < 12; j++) {
        if (zero_bits[j] < one_bits[j]) {
            gamma_rate[j] = '1';
            epsilon_rate[j] = '0';
        } else {
            gamma_rate[j] = '0';
            epsilon_rate[j] = '1';
        }
    }

    printf("First answer: %d\n", decimal_number(gamma_rate) * decimal_number(epsilon_rate));
    fclose(f);
    return 0;
}