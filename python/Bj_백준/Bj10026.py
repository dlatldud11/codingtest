# 261123 백준 적록색약
# 1. n을 입력받는다
# 2. 그래프를 입력받는다
# 3. 방문여부 그래프를 만든다
# 4. 4가지 경우의 수(R, G, B, X(R+G)) 안에서 bfs로 각 땅일 경우만 탐색하고 나온다. (땅이 끊겨져 있으면 끊긴 땅 카운팅) 위 로직은 삼중 포문으로 만든다 포문 안에서 bfs 호출
# 3중 포문이 끝난 후 각 포문으로 리턴된 땅의 갯수를 합산해서 출력한다.
# 풀이 안보고 정답까지 도출해냄!!
from collections import deque

n = int(input()) #그래프의 건수
arr = [list(input()) for _ in range(n)] #입력된 지도

xw = [0, 0, -1, 1] #상하좌우
yw = [1, -1, 0, 0] #상하좌우

def bfs(i, visited, color):
    q = deque()
    q.append(i)
    global land #땅 갯수
    visited[i[0]][i[1]] = land
    
    while q:
        x, y = q.popleft()
            
        for j in range(4):
            nx = x + xw[j]
            ny = y + yw[j]
            
            if -1 < nx < n and -1 < ny < n and visited[nx][ny] == 0:
                if color == arr[nx][ny]:
                    visited[nx][ny] = visited[x][y] #같은땅
                    q.append((nx, ny))
                elif color == 'X': #적녹색맹 
                    if arr[nx][ny] == 'R' or arr[nx][ny] == 'G':
                        visited[nx][ny] = visited[x][y] #같은땅
                        q.append((nx, ny))
                    
    
answer = []

for c in ['R', 'G', 'B', 'X']:
    visited = [ [0] * n for _ in range(n)] #방문여부
    land = 1
    for i in range(n):
        for j in range(n):
            if (arr[i][j] == c or ('X' == c and arr[i][j] != 'B')) and visited[i][j] == 0:
                bfs((i,j), visited, c)
                land += 1
                
    answer.append(max(map(max, visited)))  #리스트 순서대로 최대값 쌓아둠
    
print(sum(answer[:3]), sum(answer[2:])) # 적녹생맹 아닌 경우(R,G,B 합산), 적녹생맹인 경우(B,X 합산) 출력한다