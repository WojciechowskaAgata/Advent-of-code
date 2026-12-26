#include <stdio.h>

int main() {
    FILE *f = fopen("day2.txt", "r");
    if (f == NULL) {
        printf("Error: There is no 'day2.txt' file");
        return 1;
    }

    int l, w, h;
    int total, ribbon = 0;
    while (fscanf(f, "%dx%dx%d", &l, &w, &h) == 3) {
        //Part one
        int min_side = l * w;
        if (w*h < min_side) {
            min_side = w * h;
        }
        if (h * l < min_side) {
            min_side = h * l;
        }
        total += 2*l*w + 2*w*h + 2*h*l + min_side;

        //Part two
        int longest = l;
        if (w > longest) {
            longest = w;
        }
        if (h > longest) {
            longest = h;
        }
        ribbon += l*w*h + 2*l + 2*w + 2*h - 2*longest;

    }
    fclose(f);
    printf("First answer: %d\n", total);
    printf("Second answer: %d",ribbon);
    return 0;
}