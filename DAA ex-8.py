import streamlit as st
from itertools import permutations

INF = float("inf")


# -----------------------------
# TSP Brute Force
# -----------------------------
def tsp_brute_force(cost, n):
    cities = list(range(1, n))

    best_cost = INF
    best_path = None

    for perm in permutations(cities):
        path = [0] + list(perm) + [0]

        total_cost = 0

        for i in range(n):
            total_cost += cost[path[i]][path[i + 1]]

        if total_cost < best_cost:
            best_cost = total_cost
            best_path = path

    return best_path, best_cost


# -----------------------------
# Streamlit Page Configuration
# -----------------------------
st.set_page_config(
    page_title="TSP Solver",
    page_icon="🗺️",
    layout="wide"
)

st.title("🗺️ Travelling Salesman Problem")
st.write("Find the minimum-cost tour using the Brute Force algorithm.")


# -----------------------------
# Number of Cities
# -----------------------------
st.subheader("1. Enter Number of Cities")

n = st.number_input(
    "Number of cities",
    min_value=2,
    max_value=9,
    value=5,
    step=1
)

n = int(n)


# -----------------------------
# City Names
# -----------------------------
st.subheader("2. Enter City Names")

city_input = st.text_input(
    "Enter city names separated by commas",
    value=", ".join(
        chr(65 + i) for i in range(n)
    )
)

cities = [
    city.strip()
    for city in city_input.split(",")
    if city.strip()
]

if len(cities) != n:
    st.warning(
        f"Please enter exactly {n} city names."
    )
    st.stop()


st.write("Cities:", cities)


# -----------------------------
# Cost Matrix
# -----------------------------
st.subheader("3. Enter Cost Matrix")

st.write(
    "Enter the travel cost between every pair of cities. "
    "The diagonal values are automatically set to INF."
)

# Default matrix
default_matrix = []

for i in range(n):
    row = []

    for j in range(n):
        if i == j:
            row.append(0)
        else:
            row.append(10)

    default_matrix.append(row)


# Create matrix input
cost = []

for i in range(n):

    cols = st.columns(n)

    row = []

    for j in range(n):

        if i == j:
            cols[j].text_input(
                f"{cities[i]} → {cities[j]}",
                value="INF",
                disabled=True,
                key=f"matrix_{i}_{j}"
            )

            row.append(INF)

        else:
            value = cols[j].number_input(
                f"{cities[i]} → {cities[j]}",
                min_value=0,
                value=default_matrix[i][j],
                step=1,
                key=f"matrix_{i}_{j}"
            )

            row.append(float(value))

    cost.append(row)


# -----------------------------
# Display Matrix
# -----------------------------
st.subheader("Cost Matrix")

display_matrix = []

for i in range(n):

    row = {}

    row["City"] = cities[i]

    for j in range(n):

        if cost[i][j] == INF:
            row[cities[j]] = "INF"
        else:
            row[cities[j]] = int(cost[i][j])

    display_matrix.append(row)


st.dataframe(
    display_matrix,
    use_container_width=True,
    hide_index=True
)


# -----------------------------
# Solve Button
# -----------------------------
if st.button(
    "🚀 Find Optimal Tour",
    type="primary",
    use_container_width=True
):

    # Calculate TSP
    best_path, best_cost = tsp_brute_force(
        cost,
        n
    )

    # -------------------------
    # Result
    # -------------------------
    st.subheader("4. Optimal Solution")

    if best_path is not None:

        tour = " → ".join(
            cities[i]
            for i in best_path
        )

        st.success(
            f"Optimal Tour: {tour}"
        )

        st.metric(
            "Minimum Cost",
            int(best_cost)
        )

        # -------------------------
        # Path Verification
        # -------------------------
        st.subheader("5. Path Verification")

        verification = []

        for i in range(n):

            u = best_path[i]
            v = best_path[i + 1]

            verification.append({
                "From": cities[u],
                "To": cities[v],
                "Cost": int(cost[u][v])
            })

        st.dataframe(
            verification,
            use_container_width=True,
            hide_index=True
        )

        # -------------------------
        # Calculation
        # -------------------------
        st.subheader("6. Cost Calculation")

        calculation = []

        for i in range(n):

            u = best_path[i]
            v = best_path[i + 1]

            calculation.append(
                f"{cities[u]} → {cities[v]} = "
                f"{int(cost[u][v])}"
            )

        st.write(" + ".join(
            str(int(cost[best_path[i]][best_path[i + 1]]))
            for i in range(n)
        ))

        st.write(
            f"**Total = {int(best_cost)}**"
        )

    else:

        st.error(
            "No valid tour could be found."
        )


# -----------------------------
# Algorithm Information
# -----------------------------
with st.expander("📖 About the Algorithm"):

    st.write(
        """
        **Brute Force TSP Algorithm**

        The algorithm generates every possible ordering of the cities,
        calculates the total cost of each tour, and selects the tour
        having the minimum cost.

        For `n` cities, the number of possible tours is:

        `(n - 1)!`

        For example:

        - 4 cities → 6 tours
        - 5 cities → 24 tours
        - 6 cities → 120 tours
        - 7 cities → 720 tours
        - 8 cities → 5,040 tours
        - 9 cities → 40,320 tours

        Brute force is therefore suitable only for relatively small
        numbers of cities.
        """
    )