import os
import re
import sys
from collections import Counter, defaultdict, deque
for rows in os.scandir('/input'):
    sys.stdout = open('out'.join(rows.path.split('in')), 'w')
    for rows in re.findall('\n\D+', open(rows).read()):
        size = rows.find('\n', 1)
        start = rows.find('E')
        dist = [-('-' < row) for row in rows] + [0] * size
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in [node + 1, node - 1, node - size, node + size]:
                if dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')])