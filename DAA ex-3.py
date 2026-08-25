import streamlit as st
import heapq


# ==========================================================
# Union-Find for Kruskal
# ==========================================================
class UnionFind:

    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n

    def find(self, x):

        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])

        return self.parent[x]

    def union(self, x, y):

        rx = self.find(x)
        ry = self.find(y)

        if rx == ry:
            return False

        if self.rank[rx] < self.rank[ry]:
            rx, ry = ry, rx

        self.parent[ry] = rx

        if self.rank[rx] == self.rank[ry]:
            self.rank[rx] += 1

        return True


# ==========================================================
# Kruskal Algorithm
# ==========================================================
def kruskal(n, edges):

    # Sort edges by weight
    edges = sorted(edges)

    uf = UnionFind(n)

    mst = []
    cost = 0

    for w, u, v in edges:

        if uf.union(u, v):

            mst.append((u, v, w))
            cost += w

            if len(mst) == n - 1:
                break

    return mst, cost


# ==========================================================
# Prim Algorithm
# ==========================================================
def prim(n, adj, start=0):

    INF = float("inf")

    key = [INF] * n
    parent = [-1] * n
    in_mst = [False] * n

    key[start] = 0

    pq = [(0, start)]

    mst = []
    cost = 0

    while pq:

        w, u = heapq.heappop(pq)

        if in_mst[u]:
            continue

        in_mst[u] = True

        if parent[u] != -1:

            mst.append(
                (parent[u], u, w)
            )

            cost += w

        for v, wt in adj.get(u, []):

            if not in_mst[v] and wt < key[v]:

                key[v] = wt
                parent[v] = u

                heapq.heappush(
                    pq,
                    (wt, v)
                )

    return mst, cost


# ==========================================================
# Streamlit Configuration
# ==========================================================
st.set_page_config(
    page_title="MST - Kruskal & Prim",
    page_icon="🌳",
    layout="wide"
)

st.title("🌳 Minimum Spanning Tree")
st.write(
    "Compare Kruskal's and Prim's algorithms for finding "
    "the Minimum Spanning Tree (MST)."
)


# ==========================================================
# Number of Vertices
# ==========================================================
st.subheader("1. Enter Number of Vertices")

n = st.number_input(
    "Number of vertices",
    min_value=2,
    max_value=20,
    value=7,
    step=1
)

n = int(n)


# ==========================================================
# Vertex Names
# ==========================================================
st.subheader("2. Enter Vertex Names")

default_vertices = ", ".join(
    chr(65 + i) for i in range(n)
)

vertex_input = st.text_input(
    "Enter vertex names separated by commas",
    value=default_vertices
)

vertices = [
    x.strip()
    for x in vertex_input.split(",")
    if x.strip()
]

if len(vertices) != n:

    st.warning(
        f"Please enter exactly {n} vertex names."
    )

    st.stop()


st.write("Vertices:", vertices)


# ==========================================================
# Number of Edges
# ==========================================================
st.subheader("3. Enter Number of Edges")

m = st.number_input(
    "Number of edges",
    min_value=n - 1,
    max_value=n * (n - 1) // 2,
    value=min(10, n * (n - 1) // 2),
    step=1
)

m = int(m)


# ==========================================================
# Enter Edges
# ==========================================================
st.subheader("4. Enter Edges")

st.write(
    "Enter the two vertices and the weight for each edge."
)

edges = []

for i in range(m):

    col1, col2, col3 = st.columns(3)

    with col1:

        u_name = st.selectbox(
            f"Edge {i + 1} - From",
            vertices,
            key=f"u_{i}"
        )

    with col2:

        v_name = st.selectbox(
            f"Edge {i + 1} - To",
            vertices,
            key=f"v_{i}"
        )

    with col3:

        weight = st.number_input(
            f"Edge {i + 1} - Weight",
            min_value=0.0,
            value=1.0,
            step=1.0,
            key=f"weight_{i}"
        )

    if u_name == v_name:

        st.warning(
            f"Edge {i + 1}: From and To vertices should be different."
        )

    else:

        u = vertices.index(u_name)
        v = vertices.index(v_name)

        edges.append(
            (weight, u, v)
        )


# ==========================================================
# Starting Vertex for Prim
# ==========================================================
st.subheader("5. Prim's Starting Vertex")

start_name = st.selectbox(
    "Select starting vertex",
    vertices
)

start = vertices.index(start_name)


# ==========================================================
# Display Graph
# ==========================================================
st.subheader("6. Graph Edges")

edge_table = []

for w, u, v in edges:

    edge_table.append({
        "From": vertices[u],
        "To": vertices[v],
        "Weight": w
    })

if edge_table:

    st.dataframe(
        edge_table,
        use_container_width=True,
        hide_index=True
    )


# ==========================================================
# Run Algorithms
# ==========================================================
if st.button(
    "🚀 Find Minimum Spanning Tree",
    type="primary",
    use_container_width=True
):

    if len(edges) < n - 1:

        st.error(
            "A connected graph requires at least n - 1 edges."
        )

        st.stop()


    # ------------------------------------------------------
    # Build adjacency list
    # ------------------------------------------------------

    adj = {}

    for w, u, v in edges:

        adj.setdefault(u, []).append(
            (v, w)
        )

        adj.setdefault(v, []).append(
            (u, w)
        )


    # ------------------------------------------------------
    # Run Kruskal
    # ------------------------------------------------------

    k_mst, k_cost = kruskal(
        n,
        edges
    )


    # ------------------------------------------------------
    # Run Prim
    # ------------------------------------------------------

    p_mst, p_cost = prim(
        n,
        adj,
        start
    )


    # ======================================================
    # Results
    # ======================================================

    st.subheader("7. MST Results")

    col1, col2 = st.columns(2)


    # ======================================================
    # Kruskal Result
    # ======================================================

    with col1:

        st.markdown("### 🔵 Kruskal's MST")

        if len(k_mst) == n - 1:

            kruskal_table = []

            for u, v, w in k_mst:

                kruskal_table.append({
                    "Edge": f"{vertices[u]} - {vertices[v]}",
                    "Weight": w
                })

            st.dataframe(
                kruskal_table,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total MST Cost: {k_cost:g}"
            )

        else:

            st.error(
                "The graph is disconnected. "
                "Kruskal could not create a complete MST."
            )


    # ======================================================
    # Prim Result
    # ======================================================

    with col2:

        st.markdown("### 🟢 Prim's MST")

        if len(p_mst) == n - 1:

            prim_table = []

            for u, v, w in p_mst:

                prim_table.append({
                    "Edge": f"{vertices[u]} - {vertices[v]}",
                    "Weight": w
                })

            st.dataframe(
                prim_table,
                use_container_width=True,
                hide_index=True
            )

            st.success(
                f"Total MST Cost: {p_cost:g}"
            )

        else:

            st.error(
                "The graph is disconnected. "
                "Prim could not create a complete MST."
            )


    # ======================================================
    # Comparison
    # ======================================================

    st.subheader("8. Comparison")

    if (
        len(k_mst) == n - 1
        and len(p_mst) == n - 1
    ):

        comparison = [
            {
                "Algorithm": "Kruskal",
                "Number of Edges": len(k_mst),
                "Total Cost": k_cost
            },
            {
                "Algorithm": "Prim",
                "Number of Edges": len(p_mst),
                "Total Cost": p_cost
            }
        ]

        st.dataframe(
            comparison,
            use_container_width=True,
            hide_index=True
        )

        if k_cost == p_cost:

            st.success(
                f"Both algorithms produced the same MST cost: "
                f"{k_cost:g}"
            )

        else:

            st.warning(
                "The MST costs are different. "
                "Please check the graph input."
            )


# ==========================================================
# Algorithm Explanation
# ==========================================================
with st.expander("📖 Algorithm Explanation"):

    st.markdown(
        """
### Kruskal's Algorithm

1. Sort all edges according to their weight.
2. Select the smallest edge.
3. Check whether adding the edge creates a cycle.
4. If it does not create a cycle, add it to the MST.
5. Continue until `n - 1` edges are selected.

Kruskal uses a **Union-Find / Disjoint Set** data structure
to efficiently detect cycles.

---

### Prim's Algorithm

1. Start from a selected vertex.
2. Find the minimum-weight edge connecting the current MST
   to a vertex outside the MST.
3. Add that edge and vertex.
4. Repeat until all vertices are included.

Prim's implementation uses a **priority queue (heap)**.

---

### Important Property

For a connected, undirected, weighted graph, both algorithms
produce a Minimum Spanning Tree.

Therefore, their total MST cost should be the same, although
the selected edges can differ when the graph contains
multiple MSTs.
"""
    )
