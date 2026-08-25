import streamlit as st
import math


# --------------------------------------------------
# First Fit
# --------------------------------------------------
def first_fit(items, capacity):
    bins = []
    bin_contents = []

    for item in items:
        placed = False

        for i, space in enumerate(bins):

            if space >= item:
                bins[i] -= item
                bin_contents[i].append(item)
                placed = True
                break

        if not placed:
            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# --------------------------------------------------
# First Fit Decreasing
# --------------------------------------------------
def first_fit_decreasing(items, capacity):
    sorted_items = sorted(items, reverse=True)

    return first_fit(sorted_items, capacity)


# --------------------------------------------------
# Best Fit Decreasing
# --------------------------------------------------
def best_fit_decreasing(items, capacity):
    sorted_items = sorted(items, reverse=True)

    bins = []
    bin_contents = []

    for item in sorted_items:

        best_idx = -1
        best_space = float("inf")

        for i, space in enumerate(bins):

            remaining = space - item

            if space >= item and remaining < best_space:
                best_space = remaining
                best_idx = i

        if best_idx >= 0:

            bins[best_idx] -= item
            bin_contents[best_idx].append(item)

        else:

            bins.append(capacity - item)
            bin_contents.append([item])

    return bin_contents


# --------------------------------------------------
# Display bins
# --------------------------------------------------
def display_bins(label, bins, capacity):

    st.subheader(f"{label}")

    st.write(f"**Number of bins:** {len(bins)}")

    for i, bin_items in enumerate(bins, 1):

        used = sum(bin_items)
        remaining = capacity - used

        st.write(
            f"**Bin {i}:** "
            f"{[round(x, 2) for x in bin_items]}"
        )

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"Used: **{used:.2f}**")

        with col2:
            st.write(f"Remaining: **{remaining:.2f}**")

        progress = min(used / capacity, 1.0)

        st.progress(progress)


# --------------------------------------------------
# Streamlit configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Bin Packing",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Bin Packing Problem")

st.write(
    "Compare First Fit (FF), First Fit Decreasing (FFD), "
    "and Best Fit Decreasing (BFD) algorithms."
)


# --------------------------------------------------
# Input Items
# --------------------------------------------------
st.subheader("1. Enter Items")

item_input = st.text_input(
    "Enter item sizes separated by commas",
    value="0.5, 0.7, 0.3, 0.9, 0.2, 0.6, 0.8, 0.4, 0.1, 0.5"
)

try:

    items = [
        float(x.strip())
        for x in item_input.split(",")
        if x.strip()
    ]

except ValueError:

    st.error(
        "Please enter valid numbers separated by commas."
    )

    st.stop()


# --------------------------------------------------
# Bin Capacity
# --------------------------------------------------
st.subheader("2. Enter Bin Capacity")

capacity = st.number_input(
    "Bin capacity",
    min_value=0.01,
    value=1.0,
    step=0.1
)


# --------------------------------------------------
# Validate items
# --------------------------------------------------
if any(item <= 0 for item in items):

    st.error(
        "All item sizes must be greater than 0."
    )

    st.stop()


if any(item > capacity for item in items):

    st.error(
        "An item is larger than the bin capacity."
    )

    st.stop()


# --------------------------------------------------
# Input Summary
# --------------------------------------------------
st.subheader("3. Input Summary")

col1, col2, col3 = st.columns(3)

with col1:
    st.metric(
        "Number of Items",
        len(items)
    )

with col2:
    st.metric(
        "Total Size",
        f"{sum(items):.2f}"
    )

with col3:

    lower_bound = math.ceil(
        sum(items) / capacity
    )

    st.metric(
        "Lower Bound",
        lower_bound
    )


st.write("**Items:**", items)
st.write("**Capacity:**", capacity)


# --------------------------------------------------
# Run Algorithms
# --------------------------------------------------
if st.button(
    "🚀 Run Bin Packing Algorithms",
    type="primary",
    use_container_width=True
):

    # Run algorithms
    ff_bins = first_fit(
        items,
        capacity
    )

    ffd_bins = first_fit_decreasing(
        items,
        capacity
    )

    bfd_bins = best_fit_decreasing(
        items,
        capacity
    )


    # --------------------------------------------------
    # Results Summary
    # --------------------------------------------------
    st.subheader("4. Results Summary")

    summary = {
        "Algorithm": [
            "First Fit (FF)",
            "First Fit Decreasing (FFD)",
            "Best Fit Decreasing (BFD)"
        ],

        "Number of Bins": [
            len(ff_bins),
            len(ffd_bins),
            len(bfd_bins)
        ]
    }

    st.table(summary)


    # --------------------------------------------------
    # Comparison with Lower Bound
    # --------------------------------------------------
    st.subheader("5. Comparison")

    results = [
        ("Lower Bound", lower_bound),
        ("First Fit", len(ff_bins)),
        ("First Fit Decreasing", len(ffd_bins)),
        ("Best Fit Decreasing", len(bfd_bins))
    ]

    for name, count in results:

        if count == lower_bound:

            st.success(
                f"{name}: {count} bins ✓ Optimal lower bound achieved"
            )

        else:

            st.info(
                f"{name}: {count} bins"
            )


    # --------------------------------------------------
    # First Fit
    # --------------------------------------------------
    st.subheader("6. First Fit (FF)")

    display_bins(
        "First Fit",
        ff_bins,
        capacity
    )


    # --------------------------------------------------
    # First Fit Decreasing
    # --------------------------------------------------
    st.subheader("7. First Fit Decreasing (FFD)")

    display_bins(
        "First Fit Decreasing",
        ffd_bins,
        capacity
    )


    # --------------------------------------------------
    # Best Fit Decreasing
    # --------------------------------------------------
    st.subheader("8. Best Fit Decreasing (BFD)")

    display_bins(
        "Best Fit Decreasing",
        bfd_bins,
        capacity
    )


    # --------------------------------------------------
    # Final Summary
    # --------------------------------------------------
    st.subheader("9. Final Summary")

    st.write(
        f"""
        **Lower Bound:** {lower_bound} bins

        **First Fit (FF):** {len(ff_bins)} bins

        **First Fit Decreasing (FFD):** {len(ffd_bins)} bins

        **Best Fit Decreasing (BFD):** {len(bfd_bins)} bins
        """
    )


# --------------------------------------------------
# Algorithm Explanation
# --------------------------------------------------
with st.expander("📖 Algorithm Explanation"):

    st.markdown(
        """
### First Fit (FF)

Items are processed in their original order.

Each item is placed into the **first bin** that has enough
remaining space.

If no existing bin can hold the item, a new bin is created.

---

### First Fit Decreasing (FFD)

The items are first sorted from **largest to smallest**.

Then the First Fit algorithm is applied.

---

### Best Fit Decreasing (BFD)

The items are first sorted from **largest to smallest**.

For each item, it chooses the bin that will have the
**smallest remaining space** after placing the item.

---

### Lower Bound

The theoretical minimum number of bins is:

`ceil(total item size / bin capacity)`

The algorithms try to get as close to this lower bound as possible.
"""
    )