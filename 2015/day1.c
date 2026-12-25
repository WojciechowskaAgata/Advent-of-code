#include <stdio.h>
#include <string.h>

int main() {
    FILE *f = fopen("day1.txt","r");
    if (f == NULL) {
        printf("Error: There is no 'day1.txt' file");
        return 1;
    }

    //Part one
    char bufor[5000];
    char file[5000] = "";
    while (fgets(bufor, sizeof(bufor), f) != NULL) {
        strcat(file, bufor);
    }

    int floor = 0;
    for (int i = 0; i < strlen(file);i++) {
        if (file[i] == '(') {
            floor += 1;
        }
        else {
            floor -=1;
        }
    }
    printf("First answer: %d\n",floor);

    //Part two
    floor = 0;
    int pos = 1;
    for (int j = 0; j < strlen(file);j++) {
        if (file[j] == '(') {
            floor += 1;
        }
        else {
            floor -=1;
        }
        if (floor == -1) {
            printf("Second answer: %d", pos);
            break;
        }
        pos +=1;
    }

}