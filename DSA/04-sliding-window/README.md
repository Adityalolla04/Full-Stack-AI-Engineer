# Sliding Window

[Back to the DSA track](../README.md) · [Run the sliding window example](sliding_window.py)

## Concept

A sliding window represents a contiguous part of a sequence. Instead of recomputing a property from scratch for every range, update the current state as the left or right boundary moves. A fixed-size window has a predetermined width. A variable-size window expands and contracts to maintain a condition such as a sum bound or a set of distinct characters.

The method is most effective when removing an outgoing element and adding an incoming one is cheap, and when the property has a useful monotonic relationship with the window boundaries. The maximum sum of a fixed number of consecutive values is a simple example: adjacent windows share all but two values.

## When to use it

Use a window for contiguous substring or subarray questions involving a length, sum, frequency, or uniqueness condition. Fixed windows are natural for averages or sums of exactly k elements. Variable windows often fit longest-valid-substring and shortest-valid-range problems when expanding or shrinking can restore validity. Non-contiguous selections and properties that cannot be updated locally may need a different method.

## Complexity

When each element enters and leaves the window at most once, a sliding-window scan takes O(n) time. Maintaining counts or other state may use O(k) or O(alphabet size) space. A naive approach that recalculates each window can take O(nk), so confirm that the update really avoids rescanning.

## Decisions and pitfalls

Define whether each boundary is inclusive and exactly when a window is considered complete or valid. For variable windows, prove that shrinking after a violation cannot discard a better answer. A positive-number sum strategy may fail when negative numbers are permitted because extending a range no longer predictably increases its sum. Check a window larger than the input, repeated elements, and a valid answer at either endpoint.

## Practice steps

1. Find the largest sum among windows of exactly k consecutive values; test k equal to one, the full length, and larger than the input.
2. Find the longest substring with no repeated characters, including an empty string and repeated characters separated by other text.
3. State what changes when the left boundary moves and whether the problem's constraints justify a greedy shrink.

## Further reading

[AlgoMaster sliding window introduction](https://algomaster.io/learn/dsa/sliding-window-introduction) walks through additional fixed and variable windows.
