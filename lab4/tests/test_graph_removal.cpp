#include <gtest/gtest.h>
#include "../include/graph.h"

TEST(GraphRemovalTest, RemoveVertexWorksCorrectly) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addVertex(3);
    graph.addEdge(0, 1); // 1-2
    graph.addEdge(1, 2); // 2-3
    
    // Remove vertex 1 (value 2), which should remove both edges
    graph.removeVertex(1);
    EXPECT_EQ(graph.vertexCount(), 2);
    EXPECT_EQ(graph.edgeCount(), 0);
}

TEST(GraphRemovalTest, RemoveVertexThrowsOnInvalidIndex) {
    IncidenceGraph<int> graph;
    EXPECT_THROW(graph.removeVertex(0), std::out_of_range);
}

TEST(GraphRemovalTest, RemoveEdgeWorksCorrectly) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addEdge(0, 1);
    EXPECT_EQ(graph.edgeCount(), 1);
    
    graph.removeEdge(0);
    EXPECT_EQ(graph.edgeCount(), 0);
}

TEST(GraphRemovalTest, RemoveEdgeThrowsOnInvalidIndex) {
    IncidenceGraph<int> graph;
    EXPECT_THROW(graph.removeEdge(0), std::out_of_range);
}