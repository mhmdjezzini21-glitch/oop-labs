#include <gtest/gtest.h>
#include <vector>
#include "../include/graph.h"

TEST(GraphIteratorTest, VertexIteratorForward) {
    IncidenceGraph<std::string> graph;
    graph.addVertex("A");
    graph.addVertex("B");
    
    int count = 0;
    for (auto it = graph.verticesBegin(); it != graph.verticesEnd(); ++it) {
        count++;
    }
    EXPECT_EQ(count, 2);
}

TEST(GraphIteratorTest, VertexIteratorReverse) {
    IncidenceGraph<std::string> graph;
    graph.addVertex("A");
    graph.addVertex("B");
    
    auto it = graph.verticesRBegin();
    EXPECT_EQ(*it, "B"); // Reverse starts at the end
}

TEST(GraphIteratorTest, VertexIteratorConst) {
    IncidenceGraph<int> graph;
    graph.addVertex(10);
    
    const IncidenceGraph<int>& constGraph = graph;
    auto it = constGraph.verticesBegin();
    EXPECT_EQ(*it, 10);
}

TEST(GraphIteratorTest, EdgeIteratorForward) {
    IncidenceGraph<int> graph;
    graph.addVertex(1);
    graph.addVertex(2);
    graph.addEdge(0, 1); // Edge index 0 is (0, 1)
    
    auto it = graph.edgesBegin();
    EXPECT_EQ(it->first, 0);
    EXPECT_EQ(it->second, 1);
}

TEST(GraphIteratorTest, IncidentEdgeIteratorForward) {
    IncidenceGraph<int> graph;
    graph.addVertex(1); // v0
    graph.addVertex(2); // v1
    graph.addVertex(3); // v2
    graph.addEdge(0, 1); // e0
    graph.addEdge(0, 2); // e1
    
    std::vector<size_t> edgeIndices;
    for (auto it = graph.incidentEdgesBegin(0); it != graph.incidentEdgesEnd(0); ++it) {
        edgeIndices.push_back(*it);
    }
    
    EXPECT_EQ(edgeIndices.size(), 2);
    EXPECT_EQ(edgeIndices[0], 0);
    EXPECT_EQ(edgeIndices[1], 1);
}

TEST(GraphIteratorTest, IncidentEdgeIteratorThrowsOnInvalidVertex) {
    IncidenceGraph<int> graph;
    EXPECT_THROW(graph.incidentEdgesBegin(99), std::out_of_range);
    EXPECT_THROW(graph.incidentEdgesEnd(99), std::out_of_range);
}