#include <stdio.h>
#include <stdlib.h>

int main() {
    FILE *f = fopen("day1.txt","r");
    if (f == NULL) {
        printf("Error: There is no 'day1.txt' file");
        return 1;
    }

    char line[200];
    int lines = 0;
    while (fgets(line, sizeof(line), f) != NULL) {
        lines++;
    }
    rewind(f);

    // Part one
    int elves[lines];
    int elf = 0;
    int calories = 0;
    while (fgets(line, sizeof(line), f) != NULL) {
        if (line[0] == '\n') {
            elves[elf] = calories;
            elf++;
            calories = 0;
        } 
        else {
            calories += atoi(line);
        }
    }
    elves[elf] = calories;
    elf++;
    fclose(f);

    int max_calories = elves[0];
    for (int i = 1; i < elf; i++) {
        if (elves[i] > max_calories) {
            max_calories = elves[i];
        }
    }
    printf("First answer: %d\n",max_calories);


    // Part two
    int result = 0;
    for (int j =0;j<3;j++) {
        int idx = 0;
        for (int i = 0; i < elf; i++) {
            if (elves[i] > elves[idx]) {
                idx = i;
            }
        }
        result+=elves[idx];
        elves[idx] = 0;
    }
    printf("Second answer: %d",result);
}