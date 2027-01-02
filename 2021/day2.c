#include <stdio.h>
#include <string.h>

int main() {
    FILE *f = fopen("day2.txt","r");
    if (f == NULL) {
        printf("Error: There is no 'day2.txt' file");
        return 1;
    }

    // part one
    int depth = 0;
    int horizontal_position = 0;
    char info[100] = "";
    int value;
    while (fscanf(f,"%s %d",info, &value)== 2) {
        if (strcmp(info, "forward") == 0) {
            horizontal_position += value;
        }
        else if (strcmp(info, "down") == 0) {
            depth += value;
        }
        else {
            depth -= value;
        }
    }
    printf("First answer: %d\n",depth*horizontal_position);
    rewind(f);

    // part two
    int aim = 0;
    depth = 0;
    horizontal_position = 0;
    while (fscanf(f,"%s %d",info, &value)== 2) {
        if (strcmp(info, "forward") == 0) {
            horizontal_position += value;
            depth += aim*value;
        }
        else if (strcmp(info, "down") == 0) {
            aim += value;
        }
        else {
            aim -= value;
        }
    }
    printf("Second answer: %d\n",depth*horizontal_position);
}
