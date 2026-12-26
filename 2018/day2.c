#include <stdio.h>

int count_function(const char *text, char search) {
    int counter = 0;
    for (int i = 0; text[i] != '\0'; i++) {
        if (text[i] == search) {
            counter++;
        }
    }
    return counter;
}

int main() {
    FILE *f = fopen("day2.txt","r");
    if (f == NULL){
        printf("There is not 'day2.txt' file");
        return 1;
    }

    //PART ONE
    int counter_three = 0;
    int counter_two = 0;
    char input[256];

    while (fgets(input, sizeof(input), f) != NULL) {
        for (int i = 0; input[i] != '\0'; i++) {
            if (count_function(input, input[i]) == 3) {
                counter_three++;
                break;
            }      
        }
        for (int k = 0; input[k] != '\0'; k++) {
            if (count_function(input, input[k]) == 2) {
                counter_two++;
                break;
            }      
        }
    }
    fclose(f);
    printf("First answer: %d\n", counter_two * counter_three);
}