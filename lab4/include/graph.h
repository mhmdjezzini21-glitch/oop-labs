#pragma once
#include <vector>
#include <stdexcept>
#include <iostream>
#include <algorithm>
#include <utility>

template <typename T>
class IncidenceGraph {
public:
    // ==========================================
    // TYPE ALIASES (Required by the lab)
    // ==========================================
    // For vertices, we just use the vector's native iterators.
    using VertexIterator = typename std::vector<T>::iterator;
    using ConstVertexIterator = typename std::vector<T>::const_iterator;
    using ReverseVertexIterator = typename std::vector<T>::reverse_iterator;
    using ConstReverseVertexIterator = typename std::vector<T>::const_reverse_iterator;

    // For edges, we use the vector of pairs.
    using Edge = std::pair<int, int>;
    using EdgeIterator = typename std::vector<Edge>::iterator;
    using ConstEdgeIterator = typename std::vector<Edge>::const_iterator;
    using ReverseEdgeIterator = typename std::vector<Edge>::reverse_iterator;
    using ConstReverseEdgeIterator = typename std::vector<Edge>::const_reverse_iterator;

    // ==========================================
    // CUSTOM ITERATOR: Incident Edges
    // ==========================================
    // This iterates through the matrix row of a specific vertex
    // and only yields the edges where a '1' is present.
    class IncidentEdgeIterator {
    private:
        const std::vector<int>* row;
        size_t currentIndex;

        // Helper to skip zeros (edges not incident to this vertex)
        void skipZeros() {
            while (currentIndex < row->size() && (*row)[currentIndex] == 0) {
                currentIndex++;
            }
        }

    public:
        IncidentEdgeIterator(const std::vector<int>* r, size_t idx) : row(r), currentIndex(idx) {
            skipZeros();
        }

        // Dereference returns the index of the edge
        size_t operator*() const { return currentIndex; }

        // Forward iteration (++)
        IncidentEdgeIterator& operator++() {
            currentIndex++;
            skipZeros();
            return *this;
        }

        // Bidirectional iteration (--)
        IncidentEdgeIterator& operator--() {
            if (currentIndex > 0) {
                currentIndex--;
            }
            while (currentIndex > 0 && (*row)[currentIndex] == 0) {
                currentIndex--;
            }
            return *this;
        }

        // Comparison operators
        bool operator==(const IncidentEdgeIterator& other) const {
            return currentIndex == other.currentIndex;
        }
        bool operator!=(const IncidentEdgeIterator& other) const {
            return !(*this == other);
        }
    };

private:
    std::vector<T> vertices;
    std::vector<Edge> edges;
    std::vector<std::vector<int>> matrix; // matrix[vertex_index][edge_index]

public:
    // ==========================================
    // CONSTRUCTORS & ASSIGNMENT
    // ==========================================
    IncidenceGraph() = default;
    
    // Deep copy (handled automatically by std::vector)
    IncidenceGraph(const IncidenceGraph& other) = default;
    IncidenceGraph& operator=(const IncidenceGraph& other) = default;

    // ==========================================
    // BASIC OPERATIONS
    // ==========================================
    bool empty() const { return vertices.empty(); }
    
    void clear() {
        vertices.clear();
        edges.clear();
        matrix.clear();
    }

    void addVertex(const T& value) {
        vertices.push_back(value);
        matrix.push_back(std::vector<int>(edges.size(), 0)); // New row of zeros
    }

    void addEdge(int u, int v) {
        if (u < 0 || u >= static_cast<int>(vertices.size()) || v < 0 || v >= static_cast<int>(vertices.size()))
            throw std::out_of_range("Vertex index out of range");
        
        edges.push_back({u, v});
        int edgeIdx = edges.size() - 1;

        for (auto& row : matrix) {
            row.push_back(0); // Add new column
        }
        matrix[u][edgeIdx] = 1;
        matrix[v][edgeIdx] = 1;
    }

    void removeVertex(int vertexIdx) {
        if (vertexIdx < 0 || vertexIdx >= static_cast<int>(vertices.size()))
            throw std::out_of_range("Vertex index out of range");

        // 1. Find all edges connected to this vertex and remove them
        std::vector<Edge> newEdges;
        for (size_t i = 0; i < edges.size(); ++i) {
            if (edges[i].first != vertexIdx && edges[i].second != vertexIdx) {
                newEdges.push_back(edges[i]);
            }
        }
        edges = newEdges;

        // 2. Erase the vertex from the list
        vertices.erase(vertices.begin() + vertexIdx);

        // 3. Rebuild the matrix (simplest way to avoid index shifting bugs)
        matrix.clear();
        for (size_t i = 0; i < vertices.size(); ++i) {
            matrix.push_back(std::vector<int>(edges.size(), 0));
        }
        for (size_t i = 0; i < edges.size(); ++i) {
            matrix[edges[i].first][i] = 1;
            matrix[edges[i].second][i] = 1;
        }
    }

    void removeEdge(int edgeIdx) {
        if (edgeIdx < 0 || edgeIdx >= static_cast<int>(edges.size()))
            throw std::out_of_range("Edge index out of range");

        edges.erase(edges.begin() + edgeIdx);
        
        // Remove the column from the matrix
        for (auto& row : matrix) {
            row.erase(row.begin() + edgeIdx);
        }
    }

    // ==========================================
    // CHECKS & COUNTS
    // ==========================================
    bool hasVertex(const T& value) const {
        return std::find(vertices.begin(), vertices.end(), value) != vertices.end();
    }

    bool hasEdge(int u, int v) const {
        for (const auto& edge : edges) {
            if ((edge.first == u && edge.second == v) || (edge.first == v && edge.second == u)) {
                return true;
            }
        }
        return false;
    }

    size_t vertexCount() const { return vertices.size(); }
    size_t edgeCount() const { return edges.size(); }

    int vertexDegree(int v) const {
        if (v < 0 || v >= static_cast<int>(vertices.size())) throw std::out_of_range("Invalid vertex");
        int deg = 0;
        for (int val : matrix[v]) deg += val;
        return deg;
    }

    // ==========================================
    // ITERATORS: VERTICES
    // ==========================================
    VertexIterator verticesBegin() { return vertices.begin(); }
    VertexIterator verticesEnd() { return vertices.end(); }
    ConstVertexIterator verticesBegin() const { return vertices.begin(); }
    ConstVertexIterator verticesEnd() const { return vertices.end(); }
    
    ReverseVertexIterator verticesRBegin() { return vertices.rbegin(); }
    ReverseVertexIterator verticesREnd() { return vertices.rend(); }
    ConstReverseVertexIterator verticesRBegin() const { return vertices.rbegin(); }
    ConstReverseVertexIterator verticesREnd() const { return vertices.rend(); }

    // ==========================================
    // ITERATORS: EDGES
    // ==========================================
    EdgeIterator edgesBegin() { return edges.begin(); }
    EdgeIterator edgesEnd() { return edges.end(); }
    ConstEdgeIterator edgesBegin() const { return edges.begin(); }
    ConstEdgeIterator edgesEnd() const { return edges.end(); }

    ReverseEdgeIterator edgesRBegin() { return edges.rbegin(); }
    ReverseEdgeIterator edgesREnd() { return edges.rend(); }
    ConstReverseEdgeIterator edgesRBegin() const { return edges.rbegin(); }
    ConstReverseEdgeIterator edgesREnd() const { return edges.rend(); }

    // ==========================================
    // ITERATORS: INCIDENT EDGES
    // ==========================================
    IncidentEdgeIterator incidentEdgesBegin(int vertexIdx) const {
        if (vertexIdx < 0 || vertexIdx >= static_cast<int>(vertices.size()))
            throw std::out_of_range("Vertex index out of range");
        return IncidentEdgeIterator(&matrix[vertexIdx], 0);
    }

    IncidentEdgeIterator incidentEdgesEnd(int vertexIdx) const {
        if (vertexIdx < 0 || vertexIdx >= static_cast<int>(vertices.size()))
            throw std::out_of_range("Vertex index out of range");
        return IncidentEdgeIterator(&matrix[vertexIdx], matrix[vertexIdx].size());
    }

    // ==========================================
    // TEXT REPRESENTATION
    // ==========================================
    void print() const {
        std::cout << "Vertices: ";
        for (const auto& v : vertices) std::cout << "[" << v << "] ";
        std::cout << "\nEdges (index u-v): ";
        for (size_t i = 0; i < edges.size(); ++i) {
            std::cout << i << "(" << edges[i].first << "-" << edges[i].second << ") ";
        }
        std::cout << "\n";
    }
};