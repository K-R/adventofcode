#include <stdio.h>
#include <stdlib.h>

int static sum = 0;

int sumNumbers(int numbers[], int n) {
    for (int i = 0; i < n; i++) {
        sum += numbers[i];
    } 
    return sum;
}


typedef struct {
    int age;
    char * name;
} person;

void birthday(person * p) {
    // (*p).age ++;
    p->age++;
}


int main() {
    int numbers[] = {10, 20, 15, 10, 13};

    int *pnumbers = numbers;

    // Addresses
    for (int i = 0; i < 5; i++) {
        printf("&numbers[%d]: %p, pnumbers + %d: %p, numbers + %d: %p\n", i, &numbers[i], i, pnumbers + i, i, numbers + i);
    }

    // Values
    for (int i = 0; i < 5; i++) {
        printf("numbers[%d]: %d, *(pnumbers + %d): %d, *(numbers + %d): %d\n", i, numbers[i], i, *(pnumbers + i), i, *(numbers + i));
    }

    
    sumNumbers(numbers, 5);

    printf("The sum of the numbers before changing the numbers is %d \n", sum);

    sumNumbers(numbers, 5);

    printf("The sum of the numbers after changing the numbers is %d \n", sum);

    person * koen = (person *) malloc(sizeof(person));
    koen->age = 10;
    koen->name = "Koen";

    printf("The age of the person is %d \n", koen->age);

    birthday(koen);

    printf("The age of the person which celebrated his birthday is %d", koen->age);

    free(koen);

    return 0;
}