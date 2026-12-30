from collections import deque

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0] * vertices for _ in range(vertices)]
        self.capacity = [[0] * vertices for _ in range(vertices)]
        self.adj = [[] for _ in range(vertices)]
        
    def add_edge(self, u, v, capacity):
        self.graph[u][v] = capacity
        self.capacity[u][v] = capacity
        if v not in self.adj[u]:
            self.adj[u].append(v)
        if u not in self.adj[v]:
            self.adj[v].append(u)
        
    def bfs(self, s, t, parent):
        visited = [False] * self.V
        queue = deque([s])
        visited[s] = True
        
        while queue:
            u = queue.popleft()
            for v in range(self.V):
                if not visited[v] and self.graph[u][v] > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u
                    if v == t:
                        return True
        return False
    
    def edmonds_karp(self, source, sink):
        parent = [-1] * self.V
        max_flow = 0
        
        while self.bfs(source, sink, parent):
            path_flow = float('inf')
            s = sink
            
            while s != source:
                path_flow = min(path_flow, self.graph[parent[s]][s])
                s = parent[s]
                
            max_flow += path_flow
            
            v = sink
            while v != source:
                u = parent[v]
                self.graph[u][v] -= path_flow
                self.graph[v][u] += path_flow
                v = parent[v]
                
        return max_flow

    def get_flow(self, u, v):
        if self.capacity[u][v] > 0:
            return self.capacity[u][v] - self.graph[u][v]
        return 0

def create_logistics_network():
    g = Graph(22)
    # 0: S (Джерело),
    # 1: Термінал 1,
    # 2: Термінал 2,
    # 3: Склад 1,
    # 4: Склад 2,
    # 5: Склад 3,
    # 6: Склад 4,
    # 7-20: Магазини 1-14,
    # 21: T (Сток)
    g.add_edge(0, 1, 1000)
    g.add_edge(0, 2, 1000)
    
    g.add_edge(1, 3, 25)
    g.add_edge(1, 4, 20)
    g.add_edge(1, 5, 15)
    
    g.add_edge(2, 5, 15)
    g.add_edge(2, 6, 30)
    g.add_edge(2, 4, 10)
    
    g.add_edge(3, 7, 15)
    g.add_edge(3, 8, 10)
    g.add_edge(3, 9, 20)
    
    g.add_edge(4, 10, 15)
    g.add_edge(4, 11, 10)
    g.add_edge(4, 12, 25)
    
    g.add_edge(5, 13, 20)
    g.add_edge(5, 14, 15)
    g.add_edge(5, 15, 10)
    
    g.add_edge(6, 16, 20)
    g.add_edge(6, 17, 10)
    g.add_edge(6, 18, 15)
    g.add_edge(6, 19, 5)
    g.add_edge(6, 20, 10)
    
    for i in range(7, 21):
        g.add_edge(i, 21, 1000)
        
    return g

def decompose_flows(g):
    terminal_to_store = {(t, s): 0 for t in [1, 2] for s in range(1, 15)}
    flow_matrix = [[g.get_flow(u, v) for v in range(g.V)] for u in range(g.V)]
    
    for s_idx, store_id in [(7, 1), (8, 2), (9, 3)]:
        f = flow_matrix[3][s_idx]
        terminal_to_store[(1, store_id)] += f
        flow_matrix[1][3] -= f
        flow_matrix[3][s_idx] -= f
        
    for s_idx, store_id in [(16, 10), (17, 11), (18, 12), (19, 13), (20, 14)]:
        f = flow_matrix[6][s_idx]
        terminal_to_store[(2, store_id)] += f
        flow_matrix[2][6] -= f
        flow_matrix[6][s_idx] -= f
        
    for w_idx, terminals_list in [(4, [1, 2]), (5, [1, 2])]:
        stores = [(10, 4), (11, 5), (12, 6)] if w_idx == 4 else [(13, 7), (14, 8), (15, 9)]
        for s_idx, store_id in stores:
            s_flow = flow_matrix[w_idx][s_idx]
            if s_flow > 0:
                for t in terminals_list:
                    take = min(s_flow, flow_matrix[t][w_idx])
                    if take > 0:
                        terminal_to_store[(t, store_id)] += take
                        flow_matrix[t][w_idx] -= take
                        s_flow -= take
                        flow_matrix[w_idx][s_idx] -= take
                    if s_flow == 0:
                        break
    return terminal_to_store

if __name__ == "__main__":
    g = create_logistics_network()
    max_flow = g.edmonds_karp(0, 21)
    print(f"Максимальний потік в мережі: {max_flow} одиниць\n")
    
    decomp = decompose_flows(g)
    print("| Термінал   | Магазин     | Фактичний Потік (одиниць) |")
    print("| ---------- | ----------- | ------------------------- |")
    for t in [1, 2]:
        for s in range(1, 15):
            f = decomp[(t, s)]
            print(f"| Термінал {t} | Магазин {s:<2}  | {f:<25} |")