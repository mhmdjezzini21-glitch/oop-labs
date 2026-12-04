#include <gtest/gtest.h>
#include <vector>
#include "../include/sorting.h"

TEST(PigeonholeSortTest, SortsIntegersWithDuplicates) {
    std::vector<int> arr = {8, 3, 2, 7, 4, 6, 8};
    pigeonholeSort(arr);
    std::vector<int> expected = {2, 3, 4, 6, 7, 8, 8};
    EXPECT_EQ(arr, expected);
}

TEST(PigeonholeSortTest, HandlesEmptyArray) {
    std::vector<int> arr = {};
    pigeonholeSort(arr);
    EXPECT_TRUE(arr.empty());
}