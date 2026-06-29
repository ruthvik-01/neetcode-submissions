class Solution:
    def topKFrequent(self, nums: List[int], k: int):

        # Dictionary to store each number and its frequency
        # Example:
        # nums = [1,1,2,3,3]
        # count = {1:2, 2:1, 3:2}
        count = {}

        # Stores the final answer
        result = []

        # Count the frequency of each number
        # count.get(i, 0) returns the current frequency of i
        # If i is not in the dictionary, it returns 0
        for i in nums:
            count[i] = count.get(i, 0) + 1

        # Function used for sorting
        # 'item' is a tuple: (key, value)
        # Example: (1,3)
        # item[0] -> 1 (number)
        # item[1] -> 3 (frequency)
        def key_value(item):
            return item[1]

        # Sort the dictionary items based on frequency
        # reverse=True means highest frequency comes first
        #
        # Before sorting:
        # [(1,3), (2,2), (3,1)]
        #
        # After sorting:
        # [(1,3), (2,2), (3,1)]
        # (Already sorted in this example)
        sorted_count = sorted(count.items(), key=key_value, reverse=True)

        # IMPORTANT:
        # k is NOT the frequency.
        # k is the NUMBER OF ELEMENTS to return.
        #
        # sorted_count[:k] takes only the first k tuples.
        #
        # Example:
        # sorted_count = [(1,3), (2,2), (3,1)]
        # k = 2
        #
        # sorted_count[:2]
        # -> [(1,3), (2,2)]
        for key, value in sorted_count[:k]:

            # Append only the number (key)
            # Ignore the frequency (value)
            result.append(key)

        # Return the k most frequent elements
        return result
