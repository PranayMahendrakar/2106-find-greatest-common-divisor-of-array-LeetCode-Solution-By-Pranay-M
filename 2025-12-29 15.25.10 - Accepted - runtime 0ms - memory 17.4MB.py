class Solution:
    def findGCD(self, nums: List[int]) -> int:
        # Find GCD of min and max elements
        # Time: O(n + log(min(a,b))), Space: O(1)
        from math import gcd
        return gcd(min(nums), max(nums))