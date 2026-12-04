#pragma once
#include <string>

class Student {
public:
    std::string name;
    int grade;

    Student(std::string n, int g) : name(std::move(n)), grade(g) {}

    // Required for Gnome Sort to work
    bool operator<(const Student& other) const { return grade < other.grade; }
    bool operator>=(const Student& other) const { return grade >= other.grade; }
};