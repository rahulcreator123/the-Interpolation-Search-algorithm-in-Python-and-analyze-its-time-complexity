import streamlit as st
import random
import time
import sys

sys.setrecursionlimit(20000)


# ==========================================================
# Global comparison counter
# ==========================================================
comparisons = 0


# ==========================================================
# Partition
# ==========================================================
def partition(arr, low, high):

    global comparisons

    pivot = arr[high]

    i = low - 1

    for j in range(low, high):

        comparisons += 1

        if arr[j] <= pivot:

            i += 1

            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# ==========================================================
# Deterministic QuickSort
# ==========================================================
def deterministic_quicksort(arr, low, high):

    if low < high:

        pi = partition(
            arr,
            low,
            high
        )

        deterministic_quicksort(
            arr,
            low,
            pi - 1
        )

        deterministic_quicksort(
            arr,
            pi + 1,
            high
        )


# ==========================================================
# Randomized QuickSort
# ==========================================================
def randomized_quicksort(arr, low, high):

    if low < high:

        # Select random pivot
        rand_idx = random.randint(
            low,
            high
        )

        # Move random pivot to end
        arr[rand_idx], arr[high] = (
            arr[high],
            arr[rand_idx]
        )

        pi = partition(
            arr,
            low,
            high
        )

        randomized_quicksort(
            arr,
            low,
            pi - 1
        )

        randomized_quicksort(
            arr,
            pi + 1,
            high
        )


# ==========================================================
# Run Test
# ==========================================================
def run_test(sort_fn, arr):

    global comparisons

    a = arr[:]

    comparisons = 0

    start = time.perf_counter()

    sort_fn(
        a,
        0,
        len(a) - 1
    )

    elapsed = (
        time.perf_counter() - start
    ) * 1000

    return comparisons, elapsed, a


# ==========================================================
# Generate Input
# ==========================================================
def generate_input(input_type, n):

    if input_type == "Random":

        return [
            random.randint(1, 100000)
            for _ in range(n)
        ]

    elif input_type == "Sorted":

        return list(range(n))

    elif input_type == "Reverse":

        return list(
            range(n, 0, -1)
        )

    elif input_type == "Nearly Sorted":

        arr = list(range(n))

        # Shuffle approximately 5% of positions
        for _ in range(max(1, n // 20)):

            i = random.randint(
                0,
                n - 1
            )

            j = random.randint(
                0,
                n - 1
            )

            arr[i], arr[j] = (
                arr[j],
                arr[i]
            )

        return arr


# ==========================================================
# Streamlit Configuration
# ==========================================================
st.set_page_config(
    page_title="QuickSort Comparison",
    page_icon="⚡",
    layout="wide"
)

st.title(
    "⚡ Deterministic vs Randomized QuickSort"
)

st.write(
    "Compare the number of comparisons and execution "
    "time for Deterministic QuickSort and Randomized QuickSort."
)


# ==========================================================
# Input Section
# ==========================================================
st.subheader("1. Input Configuration")

n = st.number_input(
    "Number of elements",
    min_value=10,
    max_value=10000,
    value=5000,
    step=100
)

n = int(n)


input_type = st.selectbox(
    "Select input type",
    [
        "Random",
        "Sorted",
        "Reverse",
        "Nearly Sorted"
    ]
)


# ==========================================================
# Generate Input
# ==========================================================
if st.button(
    "🎲 Generate Input",
    use_container_width=True
):

    data = generate_input(
        input_type,
        n
    )

    st.session_state["data"] = data
    st.session_state["input_type"] = input_type

    st.success(
        f"{input_type} input generated with {n} elements."
    )


# ==========================================================
# Generate automatically if no data exists
# ==========================================================
if "data" not in st.session_state:

    st.session_state["data"] = generate_input(
        input_type,
        n
    )

    st.session_state["input_type"] = input_type


# ==========================================================
# Display Input
# ==========================================================
data = st.session_state["data"]

st.subheader("2. Input Data")

st.write(
    f"**Input Type:** {st.session_state['input_type']}"
)

st.write(
    f"**Number of Elements:** {len(data)}"
)

with st.expander("Show Input Data"):

    st.write(data)


# ==========================================================
# Run Comparison
# ==========================================================
if st.button(
    "🚀 Run QuickSort Comparison",
    type="primary",
    use_container_width=True
):

    # ------------------------------------------------------
    # Deterministic QuickSort
    # ------------------------------------------------------

    d_comps, d_time, d_sorted = run_test(
        deterministic_quicksort,
        data
    )


    # ------------------------------------------------------
    # Randomized QuickSort
    # ------------------------------------------------------

    r_comps, r_time, r_sorted = run_test(
        randomized_quicksort,
        data
    )


    # ------------------------------------------------------
    # Verify sorting
    # ------------------------------------------------------

    d_correct = d_sorted == sorted(data)
    r_correct = r_sorted == sorted(data)


    # ======================================================
    # Results
    # ======================================================

    st.subheader("3. Results")

    col1, col2 = st.columns(2)


    # ------------------------------------------------------
    # Deterministic Result
    # ------------------------------------------------------

    with col1:

        st.markdown(
            "### 🔵 Deterministic QuickSort"
        )

        st.metric(
            "Comparisons",
            f"{d_comps:,}"
        )

        st.metric(
            "Execution Time",
            f"{d_time:.2f} ms"
        )

        if d_correct:

            st.success(
                "Sorting verified ✓"
            )

        else:

            st.error(
                "Sorting verification failed."
            )


    # ------------------------------------------------------
    # Randomized Result
    # ------------------------------------------------------

    with col2:

        st.markdown(
            "### 🟢 Randomized QuickSort"
        )

        st.metric(
            "Comparisons",
            f"{r_comps:,}"
        )

        st.metric(
            "Execution Time",
            f"{r_time:.2f} ms"
        )

        if r_correct:

            st.success(
                "Sorting verified ✓"
            )

        else:

            st.error(
                "Sorting verification failed."
            )


    # ======================================================
    # Comparison Table
    # ======================================================

    st.subheader("4. Comparison Table")

    results = [
        {
            "Algorithm": "Deterministic QuickSort",
            "Comparisons": d_comps,
            "Time (ms)": round(d_time, 2)
        },
        {
            "Algorithm": "Randomized QuickSort",
            "Comparisons": r_comps,
            "Time (ms)": round(r_time, 2)
        }
    ]

    st.dataframe(
        results,
        use_container_width=True,
        hide_index=True
    )


    # ======================================================
    # Difference
    # ======================================================

    st.subheader("5. Performance Difference")

    comparison_col1, comparison_col2 = st.columns(2)

    with comparison_col1:

        if r_comps < d_comps:

            st.success(
                f"Randomized QuickSort used "
                f"{d_comps - r_comps:,} fewer comparisons."
            )

        elif d_comps < r_comps:

            st.info(
                f"Deterministic QuickSort used "
                f"{r_comps - d_comps:,} fewer comparisons."
            )

        else:

            st.info(
                "Both algorithms made the same number "
                "of comparisons."
            )


    with comparison_col2:

        if r_time < d_time:

            st.success(
                f"Randomized QuickSort was "
                f"{d_time - r_time:.2f} ms faster."
            )

        elif d_time < r_time:

            st.info(
                f"Deterministic QuickSort was "
                f"{r_time - d_time:.2f} ms faster."
            )

        else:

            st.info(
                "Both algorithms took approximately "
                "the same time."
            )


    # ======================================================
    # Sorted Output
    # ======================================================

    st.subheader("6. Sorted Output")

    with st.expander("Show Sorted Array"):

        st.write(d_sorted)


# ==========================================================
# Algorithm Explanation
# ==========================================================
with st.expander("📖 Algorithm Explanation"):

    st.markdown(
        """
### Deterministic QuickSort

The deterministic version always chooses the **last element**
as the pivot.

```text
pivot = arr[high]""")