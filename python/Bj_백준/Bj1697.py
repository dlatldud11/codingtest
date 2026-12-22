# 26.12.22 숨바꼭질

# 1. a와 b의 위치 저장
# 2. bfs 호출한다 dfs? -> 좌우순간이동 만큼 계속 넣는다 큐가 있어야 할 것 같음
# 3. 응답값을 받고 응답값과 이전 응답값의 최소 값으로 계속 저장한다.
# 4. 최종 값을 출력한다.
# 못풀었음 풀이를 보자
# 풀이 내용 BFS 너비우선탐색으로 최단경로 풀이가 맞고, 아래처럼 큐를 쓰되, 방문여부 확인하는 것도 맞고, (재방문은 하지 말아야 함)
# 다른 부분은 도달 여부 확인하는 부분이고, for문도 그냥 바로 계산해서 집어넣으면 되었고 가장 중요했던 부분은
# 현재 확인하려고 하는 자리에 이전 자리 값 + 1 을 넣어주는 코드 이부분을 생각해야 풀이가 가능했다
from collections import deque


a, b = map(int, input().split()) #수빈, 동생

visited = [-1] * (100000 + 1) #방문체크용 (방문체크를 해야 하는지?)

MAX_VALUE = 100000
MIN_VALUE = 0
    
def bfs(i):
    q = deque()
    q.append(i)
        
    while q:
        now = q.popleft()
        
        if now == b: #여기에서 바로 방문여부를 확인해준다
            print(visited[now])
            break
        else:
            for j in [now -1, now +1, now * 2]:
                if MIN_VALUE <= j <= MAX_VALUE and visited[j] == -1:
                    q.append(j)
                    visited[j] = visited[now] + 1
      
visited[a] = 0                        
bfs(a)