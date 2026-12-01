from collections import deque

tree = {
    "Завод": ["Основное производство", "Логистика", "Техническая служба"],
    "Основное производство": ["Литейный цех", "Сборочный цех"],
    "Логистика": ["Склад готовой продукции", "Транспортный отдел"],
    "Сборочный цех": ["Участок монтажа"],
    "Техническая служба": [],
    "Литейный цех": [],
    "Склад готовой продукции": [],
    "Транспортный отдел": [],
    "Участок монтажа": [],
}
root = "Завод"

def get_leaves(tree, node=root, acc=None):
    """возвращает список листьев дерева"""
    if acc is None:
        acc = []

    children = tree.get(node, [])
    if not children:
        acc.append(node)
        return acc

    for child in children:
        get_leaves(tree, child, acc)

    return acc

def tree_height(tree, node=root):
    """возвращает высоту дерева"""
    children = tree.get(node, [])
    if not children:
        return 0
    return 1 + max(tree_height(tree, child) for child in children)

def find_path(tree, target, node=root, path=None):
    """возвращает путь от корня до узла"""
    if path is None:
        path = []

    if node == target:
        return path

    for child in tree.get(node, []):
        found = find_path(tree, target, child, path+[child])
        if found is not None:
            return found
    return None

print('\n\n','ЗАДАНИЕ 1')
print(get_leaves(tree))
print(tree_height(tree))
print('->'.join(find_path(tree, 'Участок монтажа')), '\n\n\n')


############



class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        """добавляет идентификатор в дерево"""
        if self.root is None:
            self.root = BSTNode(key)
            return

        current = self.root
        while True:
            if key < current.key:
                if current.left is None:
                    current.left = BSTNode(key)
                    return 
                current = current.left

            elif key > current.key:
                if current.right is None:
                    current.right = BSTNode(key)
                    return
                current = current.right

            else:
                return

    def search(self, key):
        """возвращает последовательность посещенных узлов до нужного"""
        visited = []
        current = self.root

        while current is not None:
            visited.append(current.key)

            if key == current.key:
                return visited
            
            elif current.key > key:
                current = current.left

            else:
                current = current.right

        return None

    def height(self):
        """возвращает высоту дерева"""
        def get_height(node):
            if node is None:
                return -1
            return 1 + max(get_height(node.left), get_height(node.right))

        return get_height(self.root)

keys = [45, 25, 65, 15, 35, 55, 75, 60]

bst = BST()
for key in keys:
    bst.insert(key)

print('ЗАДАНИЕ 2')
print('поиск 60', bst.search(60))
print('поиск 58', bst.search(58))
print('высота', bst.height())

bst1 = BST()
for key in sorted(keys):
    bst1.insert(key)

print('новая высота', bst1.height(), '\n\n\n')


###########


vertices = ["A", "B", "C", "D", "E", "F", "G"]
edges = [
    ("A", "B"), ("A", "C"),
    ("B", "D"), ("C", "D"),
    ("C", "E"), ("D", "E"),
    ("E", "F"), ("E", "C"),
]

graph = {}
for vertex in vertices:
    graph[vertex] = []

for edge in edges:
    x, y = edge
    graph[x].append(y)


def build_matrix(vertices, graph):
    """строит матрицу смежности"""
    matrix = []
    for vertex in vertices:
        row = []
        for neighbour in vertices:
            row.append(1 if neighbour in graph[vertex] else 0)
        matrix.append(row)
    return matrix

def value_of_edges(graph, vertex):
    """возвращает количество входящих и исходящих ребер"""
    out_degree = len(graph.get(vertex, []))
    in_degree = sum(1 for neighbours in graph.values()
                    for neighbour in neighbours
                    if neighbour == vertex
                    )
    return in_degree, out_degree

def isolated_vertices(graph):
    result = []
    for vertex in graph:
        in_degree, out_degree = value_of_edges(graph, vertex)
        if in_degree == 0 and out_degree == 0:
            result.append(vertex)
    return result

def shortest_path(graph, start, end):
    """возвращает True если есть путь от start до end"""
    if start == end:
        return [start]
    parent = {start:None}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for nb in graph.get(node, []):
            if nb not in parent:
                parent[nb] = node

                if nb == end:
                    route = [end]
                    while parent[route[-1]] is not None:
                        route.append(parent[route[-1]])
                    return list(reversed(route))
                queue.append(nb)
    return None

def has_cycle(graph):
    """находит цикл или возвращает None"""
    for u, adj in graph.items():
        for v in adj:
            back = shortest_path(graph, v, u)
            if back is not None:
                return back + [v]
    return None

print('ЗАДАНИЕ 3')
print(graph)

matrix = build_matrix(vertices, graph)
print("    " + " ".join(f"{v[:5]:>4}" for v in vertices), '\n')
for i, v in enumerate(vertices):
    print(f"{v:4}" + " ".join(f"{cell:>4}" for cell in matrix[i]))

in_degree, out_degree = value_of_edges(graph, 'C')
print('входящих', in_degree, 'исходящих', out_degree)

print('изолированные вершины:', isolated_vertices(graph))

cycle = has_cycle(graph)
if cycle:
    print('цикл', '->'.join(cycle), '\n\n')
else:
    print('нет циклов', '\n\n\n')


#########



def shortest_path(graph, start, end):
    """возвращает True если есть путь от start до end"""
    if start == end:
        return [start]
    parent = {start:None}
    queue = deque([start])

    while queue:
        node = queue.popleft()
        for nb in graph.get(node, []):
            if nb not in parent:
                parent[nb] = node

                if nb == end:
                    route = [end]
                    while parent[route[-1]] is not None:
                        route.append(parent[route[-1]])
                    return list(reversed(route))
                queue.append(nb)
    return None

print('ЗАДАНИЕ 4')
print(shortest_path(graph, 'A', 'G'))
print(shortest_path(graph, 'F', 'A'))

