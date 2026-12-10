class Solution:
    def reverseBits(self, n: int) -> int:
        for i in range(16):
            left = (n >> (31 - i)) & 1
            right = (n >> i) & 1

            if left != right:
                n ^= (1 << (31 - i)) | (1 << i)

        return n