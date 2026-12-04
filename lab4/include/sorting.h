#pragma once
#include <vector>
#include <algorithm>
#include <stdexcept>

// 1. Generic Gnome Sort (Works with any type that has operator< defined)
template <typename T>
void gnomeSort(std::vector<T>& arr) {
    int index = 0;
    while (index < static_cast<int>(arr.size())) {
        if (index == 0 || arr[index] >= arr[index - 1]) {
            index++;
        } else {
            std::swap(arr[index], arr[index - 1]);
            index--;
        }
    }
}

// 2. Pigeonhole Sort 
// We add 'inline' so the linker doesn't complain about multiple definitions.
inline void pigeonholeSort(std::vector<int>& arr) {
    if (arr.empty()) return;
    
    int minVal = *std::min_element(arr.begin(), arr.end());
    int maxVal = *std::max_element(arr.begin(), arr.end());
    int range = maxVal - minVal + 1;

    std::vector<std::vector<int>> holes(range);
    for (int x : arr) {
        holes[x - minVal].push_back(x);
    }

    int idx = 0;
    for (const auto& hole : holes) {
        for (int x : hole) {
            arr[idx++] = x;
        }
    }
}