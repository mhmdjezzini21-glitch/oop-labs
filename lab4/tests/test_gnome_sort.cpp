#include <gtest/gtest.h>
#include <vector>
#include "../include/sorting.h"
#include "../include/student.h"

TEST(GnomeSortTest, SortsIntegers) {
    std::vector<int> arr = {5, 1, 4, 2, 8};
    gnomeSort(arr);
    std::vector<int> expected = {1, 2, 4, 5, 8};
    EXPECT_EQ(arr, expected);
}

TEST(GnomeSortTest, SortsCustomClass) {
    std::vector<Student> students = {Student("A", 80), Student("B", 95), Student("C", 70)};
    gnomeSort(students);
    EXPECT_EQ(students[0].name, "C");
    EXPECT_EQ(students[1].name, "A");
    EXPECT_EQ(students[2].name, "B");
}

TEST(GnomeSortTest, HandlesEmptyArray) {
    std::vector<int> arr = {};
    gnomeSort(arr);
    EXPECT_TRUE(arr.empty());
}

TEST(GnomeSortTest, HandlesSingleElement) {
    std::vector<int> arr = {42};
    gnomeSort(arr);
    EXPECT_EQ(arr[0], 42);
}