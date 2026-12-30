# 백준 7562 나이트의 이동
# 261230 움직이는 칸 수만 특수하게 처리하고 BFS호출해서 해결하는 것으로 하기
from collections import deque

tc = int(input()) #테스트케이스 건수

# (-2, +1), (-1, +2), (+1, +2), (+2, +1), (-2, -1), (-1, -2), (+1, -2), (+2, -1)
wx = [-2, -1, 1, 2, -2, -1, 1, 2]
wy = [1, 2, 2, 1, -1, -2, -2, -1]


def bfs(x, y, visited):
    global tx, ty, n
    q = deque()
    
    visited[x][y] = 1 #방문처리
    q.append((x, y))
    
    while q:
        nx, ny = q.popleft()
        
        for i in range(8):
            if 0 <= nx + wx[i] < n and  0 <= ny + wy[i] < n and visited[nx + wx[i]][ny + wy[i]] == 0:
                visited[nx + wx[i]][ny + wy[i]] = visited[nx][ny] + 1 #방문처리
                
                if nx + wx[i] == tx and ny + wy[i] == ty:
                    print(visited[nx + wx[i]][ny + wy[i]] -1)
                    # print(visited)
                else:
                    q.append((nx + wx[i], ny + wy[i]))
    

for i in range(tc):
    n = int(input()) #변의갯수
    fx, fy = map(int, input().split()) #출발지
    tx, ty = map(int, input().split()) #도착지
    
    visited = [ [0] * n for _ in range(n)]
    #여기서 bfs를 호출해서 최단거리를 추출하고 출력하기
    
    if fx == tx and fy == ty:
        print(0)
    else:
        bfs(fx, fy, visited)