class Solution:
    def calPoints(self, operations: list[str]) -> int:
        st=[]
        for op in operations:
            if op == "C":
                st.pop()
            elif op == "D":
                top=st[-1]
                st.append(top*2)
            elif op == "+":
                firstTop=st[-1]
                secondTop=st[-2]
                st.append(firstTop+secondTop)
            else:
                st.append(int(op))

        return sum(st)
