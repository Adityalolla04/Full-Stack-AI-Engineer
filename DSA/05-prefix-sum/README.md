# Prefix Sum

[Back to the DSA track](../README.md) · [Run the prefix sum example](prefix_sum.py)

## Concept

A prefix sum stores cumulative totals from the start of a sequence. With a leading zero, each prefix entry represents the total before its corresponding position. A sum over a range can then be found by subtracting the total before the range from the total through its end.

This technique trades a one-time preparation pass for fast repeated queries. The same idea applies to counts, frequencies, and other values that can be accumulated and subtracted. It is especially useful when the underlying sequence stays fixed while many questions ask about different ranges.

## When to use it

Use prefix sums when many sum queries cover contiguous ranges, or when subarray totals must be calculated repeatedly. A moving window is often simpler for one sequential query over windows; a prefix table is more convenient for many arbitrary range requests. If values change frequently, a static prefix array becomes stale, and a data structure designed for updates may be more appropriate.

## Complexity

Building a prefix array takes O(n) time and O(n) additional space. Each range-sum query then takes O(1). Without preprocessing, q range queries may require O(qn) work in the worst case; with prefixes, the total is O(n + q). The answer's range convention does not change the asymptotic cost.

## Decisions and pitfalls

Choose one endpoint convention and use it consistently. An inclusive range needs the prefix immediately after its right endpoint; an exclusive range uses different positions. A leading zero makes ranges beginning at index zero behave uniformly. Confirm indices are in bounds, and remember that a static prefix array does not support arbitrary value updates without rebuilding or using a more advanced structure.

## Practice steps

1. Answer multiple inclusive range-sum queries against one immutable list.
2. Count subarrays whose total equals a target by combining prefix totals with a frequency table.
3. Test a range that starts at the first element, a one-element range, and a range that ends at the last element.

## Further reading

[AlgoMaster prefix sum introduction](https://algomaster.io/learn/dsa/prefix-sum-introduction) covers common range-query variations.
