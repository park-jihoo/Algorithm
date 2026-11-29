class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(x, y):
            rx, ry = find(x), find(y)
            if rx != ry:
                parent[ry] = rx

        result = []

        for u, v in requests:
            root_u = find(u)
            root_v = find(v)

            # 이미 같은 그룹이면 성공
            if root_u == root_v:
                result.append(True)
                continue

            # Restriction 위반 여부 검사
            conflict = False

            for x, y in restrictions:
                root_x = find(x)
                root_y = find(y)

                if ((root_x == root_u and root_y == root_v) or
                    (root_x == root_v and root_y == root_u)):
                    conflict = True
                    break

            if conflict:
                result.append(False)
            else:
                union(root_u, root_v)
                result.append(True)

        return result