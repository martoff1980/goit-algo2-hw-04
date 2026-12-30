import unittest
from task1 import Graph, create_logistics_network, decompose_flows

class TestLogisticsFlowNetwork(unittest.TestCase):
    
    def test_graph_initialization(self):
        g = create_logistics_network()
        self.assertEqual(g.V, 22)
        self.assertEqual(g.capacity[0][1], 1000)
        self.assertEqual(g.capacity[0][2], 1000)
        self.assertEqual(g.capacity[1][3], 25)
        self.assertEqual(g.capacity[1][4], 20)
        self.assertEqual(g.capacity[1][5], 15)
        self.assertEqual(g.capacity[2][5], 15)
        self.assertEqual(g.capacity[2][6], 30)
        self.assertEqual(g.capacity[2][4], 10)
        
    def test_max_flow_value(self):
        g = create_logistics_network()
        max_flow = g.edmonds_karp(0, 21)
        self.assertEqual(max_flow, 115)
        
    def test_flow_conservation_and_capacities(self):
        g = create_logistics_network()
        max_flow = g.edmonds_karp(0, 21)
        
        for t in [1, 2]:
            inflow = g.get_flow(0, t)
            outflow = sum(g.get_flow(t, w) for w in [3, 4, 5, 6])
            self.assertEqual(inflow, outflow)
            
        for w in [3, 4, 5, 6]:
            inflow = sum(g.get_flow(t, w) for t in [1, 2])
            outflow = sum(g.get_flow(w, s) for s in range(7, 21))
            self.assertEqual(inflow, outflow)
            
        for u in range(g.V):
            for v in range(g.V):
                self.assertTrue(g.get_flow(u, v) <= g.capacity[u][v])
                
    def test_flow_decomposition(self):
        g = create_logistics_network()
        g.edmonds_karp(0, 21)
        decomp = decompose_flows(g)
        
        total_decomposed = sum(decomp.values())
        self.assertEqual(total_decomposed, 115)
        self.assertEqual(decomp[(1, 1)], 15)
        self.assertEqual(decomp[(1, 2)], 10)
        self.assertEqual(decomp[(1, 3)], 0)
        self.assertEqual(decomp[(2, 10)], 20)
        self.assertEqual(decomp[(2, 11)], 10)
        self.assertEqual(decomp[(2, 12)], 0)

    def test_small_custom_graph(self):
        g = Graph(4)
        g.add_edge(0, 1, 10)
        g.add_edge(0, 2, 5)
        g.add_edge(1, 2, 15)
        g.add_edge(1, 3, 10)
        g.add_edge(2, 3, 10)
        
        max_flow = g.edmonds_karp(0, 3)
        self.assertEqual(max_flow, 15)

if __name__ == '__main__':
    unittest.main()