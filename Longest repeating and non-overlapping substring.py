class Solution:
    def longestSubstring(self, s , n):
        # code here
        # Create a 2D array dp of size (n+1) x (n+1)
        dp = [[0] * (n+1) for _ in range(n+1)]
        
        max_length = 0
        end_index = 0
        
        # Calculate dp array
        for i in range(1, n+1):
            for j in range(i+1, n+1):
                if s[i-1] == s[j-1] and dp[i-1][j-1] < j - i:
                    dp[i][j] = dp[i-1][j-1] + 1
                    if dp[i][j] > max_length:
                        max_length = dp[i][j]
                        end_index = i
        
        # Extract the repeating non-overlapping substring
        if max_length == 0:
            return "-1"
        else:
            return s[end_index - max_length:end_index]
