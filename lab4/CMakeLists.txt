cmake_minimum_required(VERSION 3.10)
project(Lab4 CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_FLAGS "${CMAKE_CXX_FLAGS} --coverage -fprofile-arcs -ftest-coverage")

include_directories(include)

add_executable(lab4_app src/main.cpp)

# Testing
enable_testing()
find_package(GTest REQUIRED)
include_directories(${GTEST_INCLUDE_DIRS})

# Notice how we list all 5 test files here:
add_executable(lab4_tests 
    tests/test_gnome_sort.cpp
    tests/test_pigeonhole_sort.cpp
    tests/test_graph_basic.cpp
    tests/test_graph_removal.cpp
    tests/test_graph_iterators.cpp
)
target_link_libraries(lab4_tests GTest::gtest GTest::gtest_main)
add_test(NAME Lab4Tests COMMAND lab4_tests)