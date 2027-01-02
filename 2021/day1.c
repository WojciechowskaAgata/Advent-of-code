#include <stdio.h>

int main() {
    FILE *f = fopen("day1.txt","r");
    if (f == NULL) {
        printf("Error: There is no 'day1.txt' file");
        return 1;
    }
    // part one
    int previous;
    int current;
    int result = 0;
    fscanf(f,"%d",&previous);
    while (fscanf(f,"%d",&current)==1) {
        if (current > previous) {
            result += 1;
        }
        previous = current;
    }
    printf("First answer: %d\n",result);

    rewind(f);
    //part two
    result = 0;
    int window_a = 0;
    int window_b = 0;
    int window_c = 0;
    int a_counter = 0;
    int b_counter = 0;
    int c_counter = 0;
    int previous_window = 0;
    int measurement;
    for (int i = 0; i<3;i++) {
        fscanf(f,"%d",&measurement);
        if (i == 0) {
            window_a += measurement;
            a_counter++;
        }
        else if (i == 1) {
            window_a += measurement;
            a_counter++;
            window_b += measurement;
            b_counter++;
        }
        else {
            window_a += measurement;
            a_counter++;
            window_b += measurement;
            b_counter++;
            window_c += measurement;
            c_counter++;
        }
    }
    previous_window = window_a;
    a_counter = 0;
    window_a = 0;
    while (fscanf(f,"%d",&measurement)==1) {
        if (a_counter == 1) {
            window_b += measurement;
            window_a += measurement;
            window_c += measurement;
            b_counter +=1;
            a_counter +=1;
            c_counter+=1;
        }
        else if (a_counter == 2 || a_counter == 0) {
            window_a += measurement;
            window_b += measurement;
            window_c += measurement;
            a_counter +=1;
            b_counter += 1;
            c_counter +=1;
        }
        if (a_counter == 3) {
            if (previous_window < window_a) {
                result +=1;
            }
            previous_window = window_a;
            a_counter = 0;
            window_a = 0;
        }
        else if (b_counter == 3) {
            if (previous_window < window_b) {
                result +=1;
            }
            previous_window = window_b;
            b_counter = 0;
            window_b = 0;
        }
        else if (c_counter == 3) {
            if (previous_window < window_c) {
                result +=1;
            }
            previous_window = window_c;
            c_counter = 0;
            window_c = 0;
        }
    }
    printf("Second answer: %d",result);
}