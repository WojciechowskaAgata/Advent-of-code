#include <stdio.h>
#include <math.h>

int main(){
    FILE *f = fopen("day1.txt","r");
    if (f == NULL){
        printf("Error: There is no 'day1.txt' file.");
        return 1;
    }
    // part one
    int total = 0;
    int current;
    while (fscanf(f,"%d",&current) == 1) {
        total += floor(current/3)-2;
    }
    printf("First answer: %d\n",total);
    rewind(f);
    
    //part two
    int total2 = 0;
    while (fscanf(f,"%d",&current) == 1) {
        while (floor(current/3)-2 > 0) {
            total2 += floor(current/3)-2;
            current = floor(current/3)-2;
        }
    }
    printf("Second answer: %d",total2);
    fclose(f);
    return 0;
}