class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ''

        t_chars = {}
        for ch in t:
            t_chars[ch] = t_chars.get(ch, 0) + 1

        window_chars = {}
        required = len(t_chars)
        formed = 0

        min_win = float('inf')
        start_idx = -1
        l = 0

        for r in range(len(s)):
            ch = s[r]
            window_chars[ch] = window_chars.get(ch, 0) + 1

            if ch in t_chars and window_chars[ch] == t_chars[ch]:
                formed += 1

            while formed == required:
                w = r - l + 1

                if w < min_win:
                    min_win = w
                    start_idx = l

                left = s[l]

                if left in t_chars and window_chars[left] == t_chars[left]:
                    formed -= 1

                window_chars[left] -= 1
                l += 1

        if start_idx == -1:
            return ''

        return s[start_idx:start_idx + min_win]