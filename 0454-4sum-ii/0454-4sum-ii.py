
class Solution:
    def fourSumCount(self, nums1, nums2, nums3, nums4):
        hashmap = {}

        # Store the sum frequencies of nums1 and nums2
        for a in nums1:
            for b in nums2:
                total = a + b
                hashmap[total] = hashmap.get(total, 0) + 1

        count = 0

        # Find complementary sums in nums3 and nums4
        for c in nums3:
            for d in nums4:
                total = c + d
                count += hashmap.get(-total, 0)

        return count
