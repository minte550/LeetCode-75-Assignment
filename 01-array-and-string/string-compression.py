class Solution:
    def compress(self, chars: list[str]) -> int:
        write = 0
        read = 0

        while read < len(chars):
            ch = chars[read]
            start = read
            while read < len(chars) and chars[read] == ch:
                read += 1

            chars[write] = ch
            write += 1

            count = read - start
            if count > 1:
                for digit in str(count):
                    chars[write] = digit
                    write += 1

        return write
