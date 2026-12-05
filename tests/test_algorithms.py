import unittest
from algorithms.sorting import merge_sort_parcels
from algorithms.knapsack import select_parcels
from algorithms.dijkstra import shortest_path
from algorithms.tsp import nearest_neighbor_tour

class AlgorithmTests(unittest.TestCase):
    def test_sorting(self):
        p = [{"id":"b","deadline":"11:00","priority":2},
             {"id":"a","deadline":"09:00","priority":1}]
        self.assertEqual([x["id"] for x in merge_sort_parcels(p)], ["a","b"])

    def test_knapsack(self):
        p = [{"id":"a","weight":2,"value":3},{"id":"b","weight":3,"value":5},
             {"id":"c","weight":4,"value":6}]
        selected, weight, value, _ = select_parcels(p, 5)
        self.assertEqual((weight, value), (5, 8))
        self.assertEqual({x["id"] for x in selected}, {"a","b"})

    def test_dijkstra(self):
        g = {"A":{"B":2,"C":8},"B":{"A":2,"C":3},"C":{"A":8,"B":3}}
        distance, path = shortest_path(g, "A", "C")
        self.assertEqual(distance, 5)
        self.assertEqual(path, ["A","B","C"])

    def test_tsp(self):
        g = {"DEPOT":{"A":2,"B":5},"A":{"DEPOT":2,"B":1},"B":{"DEPOT":5,"A":1}}
        route, distance = nearest_neighbor_tour(g, "DEPOT", ["A","B"])
        self.assertEqual(route[0], "DEPOT")
        self.assertEqual(route[-1], "DEPOT")
        self.assertEqual(distance, 6)

if __name__ == "__main__":
    unittest.main()
