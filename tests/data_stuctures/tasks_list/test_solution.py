from tasks.data_stuctures.tasks_list.solution import solution, Node


def test_solution_is_callable():
    assert callable(solution)


def test_single_node(capsys):
    node = Node("single")
    solution(node)
    captured = capsys.readouterr()
    assert captured.out.strip() == "single"


def test_multiple_nodes(capsys):
    node3 = Node("node3")
    node2 = Node("node2", node3)
    node1 = Node("node1", node2)
    node0 = Node("node0", node1)

    solution(node0)
    captured = capsys.readouterr()
    assert captured.out.strip() == "node0\nnode1\nnode2\nnode3"


def test_numeric_values(capsys):
    node3 = Node(3)
    node2 = Node(2, node3)
    node1 = Node(1, node2)
    solution(node1)
    captured = capsys.readouterr()
    assert captured.out.strip() == "1\n2\n3"


def test_long_list(capsys):
    head = Node(0)
    cur = head
    for i in range(1, 100):
        cur.next_item = Node(i)
        cur = cur.next_item

    solution(head)
    captured = capsys.readouterr()
    expected = "\n".join(str(i) for i in range(100))
    assert captured.out.strip() == expected
