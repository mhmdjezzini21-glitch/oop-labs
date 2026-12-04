#include <gtest/gtest.h>
#include "../include/graph.h"

TEST(GraphBasicTest, DefaultConstructorCreatesEmptyGraph) {
    IncidenceGraph<std::string> graph;
    EXPECT_TRUE(graph.empty());
}

TEST(GraphBasicTest, AddVertexIncreasesCount) {
    IncidenceGraph<int> graph;
    graph.addVertex(10);
    graph.addVertex(20);
    EXPECT_EQ(graph.vertexCount(), 2);
    EXPECT_FALSE(graph.empty());
}

TEST(GraphBasicTest, HasVertexReturnsCorrectBoolean) {
    IncidenceGraph<std::string> graph;
    graph.addVertex("A");
    EXPECT_TRUE(graph.hasVertex("A"));
    EXPECT_FALSE(graph.hasVertex("B"));
}

TEST(GraphBasicTest, AddEdgeIncreasesCount) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addEdge(0, 1);
    EXPECT_EQ(graph.edgeCount(), 1);
}

TEST(GraphBasicTest, AddEdgeThrowsOnInvalidIndex) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    EXPECT_THROW(graph.addEdge(0, 5), std::out_of_range);
}

TEST(GraphBasicTest, HasEdgeReturnsCorrectBoolean) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addEdge(0, 1);
    EXPECT_TRUE(graph.hasEdge(0, 1));
    EXPECT_TRUE(graph.hasEdge(1, 0)); // Undirected
    EXPECT_FALSE(graph.hasEdge(0, 0));
}

TEST(GraphBasicTest, VertexDegreeIsCalculatedCorrectly) {
    IncidenceGraph<int> graph;
    graph.addVertex(1); // 0
    graph.addVertex(2); // 1
    graph.addVertex(3); // 2
    graph.addEdge(0, 1); // Edge 0
    graph.addEdge(0, 2); // Edge 1
    EXPECT_EQ(graph.vertexDegree(0), 2);
    EXPECT_EQ(graph.vertexDegree(1), 1);
}

TEST(GraphBasicTest, VertexDegreeThrowsOnInvalidIndex) {
    IncidenceGraph<int> graph;
    EXPECT_THROW(graph.vertexDegree(99), std::out_of_range);
}

TEST(GraphBasicTest, ClearEmptiesTheGraph) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addEdge(0, 1);
    
    graph.clear();
    EXPECT_TRUE(graph.empty());
    EXPECT_EQ(graph.vertexCount(), 0);
    EXPECT_EQ(graph.edgeCount(), 0);
}

TEST(GraphBasicTest, CopyConstructorCreatesDeepCopy) {
    IncidenceGraph<int> graph1;
    graph1.addVertex(10);
    
    IncidenceGraph<int> graph2 = graph1;
    graph2.addVertex(20);
    
    EXPECT_EQ(graph1.vertexCount(), 1);
    EXPECT_EQ(graph2.vertexCount(), 2);
}