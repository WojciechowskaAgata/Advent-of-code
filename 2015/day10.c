#include <stdio.h>
#include <string.h>

void function(char input[], char output[]) {
    char previous = '\0';
    int counter;
    int pos = 0;
    int len = strlen(input);

    for (int i = 0; i < len; i++) {
        counter = 0;
        if (input[i] != previous) {
            for (int k = i; k < len; k++) {
                if (input[k] == input[i]) {
                    counter += 1;
                } else {
                    break;
                }
            }
            output[pos++] = '0' + counter;
            output[pos++] = input[i];
            previous = input[i];
        }
    }
    output[pos] = '\0';
}

int main() {
    FILE *f = fopen("day10.txt", "r");
    if (f == NULL) {
        printf("Error: There is no 'day10.txt' file");
        return 1;
    }

    static char current[10000000];
    static char next[10000000];
    fscanf(f, "%s", &current);
    fclose(f);

    for (int j = 0; j < 40; j++) {
        function(current, next);
        strcpy(current, next);
    }

    printf("First answer: %d\n", strlen(current));

    for (int j = 0; j < 10; j++) {
        function(current, next);
        strcpy(current, next);
    }
    printf("Second answer: %d\n", strlen(current));
}