from src.lab6_intelligent_search.services.search_service import find_route

def test_astar_route():
    result = find_route('A', 'F')

    valid_paths = [
        ['A', 'B', 'E', 'F'],
        ['A', 'C', 'F']
    ]

    assert result['path'] in valid_paths

if __name__ == "__main__":
    test_astar_route()
    print("Test A* ejecutado correctamente")