class Solution:
    def calPoints(self, operations: list[str]) -> int:
        stack = []

        for o in operations:
            if o == '+':
                stack.append(stack[-1] + stack[-2])

            elif o == 'C':
                stack.pop()

            elif o == 'D':
                stack.append(stack[-1] * 2)

            else:
                stack.append(int(o))

        total = 0

        for num in stack:
            total += num

        return total


obj = Solution()
a = obj.calPoints(["5", "-2", "4", "C", "D", "9", "+", "+"])

print(a)