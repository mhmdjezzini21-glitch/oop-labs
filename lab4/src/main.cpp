#include <iostream>
#include <vector>
#include "../include/sorting.h"
#include "../include/student.h"
#include "../include/graph.h"

void demoSorting() {
    std::vector<int> nums = {4, 2, 8, 1};
    std::cout << "Before Gnome Sort: ";
    for (int n : nums) std::cout << n << " ";
    gnomeSort(nums);
    std::cout << "\nAfter Gnome Sort:  ";
    for (int n : nums) std::cout << n << " ";
    std::cout << "\n\n";

    std::vector<Student> students = {Student("Alice", 90), Student("Bob", 75), Student("Charlie", 85)};
    gnomeSort(students);
    std::cout << "Students sorted by grade:\n";
    for (const auto& s : students) std::cout << s.name << ": " << s.grade << "\n";
    std::cout << "\n";
}

void demoGraph() {
    IncidenceGraph<std::string> graph;
    graph.addVertex("A");
    graph.addVertex("B");
    graph.addVertex("C");
    
    graph.addEdge(0, 1); // A-B
    graph.addEdge(1, 2); // B-C

    std::cout << "Graph has " << graph.vertexCount() << " vertices and " << graph.edgeCount() << " edges.\n";
    std::cout << "Degree of B: " << graph.vertexDegree(1) << "\n";
    std::cout << "Edge A-B exists? " << (graph.hasEdge(0, 1) ? "Yes" : "No") << "\n";
}

int main() {
    int choice = -1;
    while (choice != 0) {
        std::cout << "\n--- LAB 4 MENU ---\n";
        std::cout << "1. Demo Sorting (Task 1)\n";
        std::cout << "2. Demo Graph (Task 2)\n";
        std::cout << "0. Exit\n";
        std::cout << "Choice: ";
        std::cin >> choice;

        switch (choice) {
            case 1: demoSorting(); break;
            case 2: demoGraph(); break;
            case 0: std::cout << "Exiting...\n"; break;
            default: std::cout << "Invalid choice.\n";
        }
    }
    return 0;
}