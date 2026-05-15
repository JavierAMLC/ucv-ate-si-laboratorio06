from src.lab6_intelligent_search.bayesian.disease_network import inference

def test_bayesian():
    result = inference.query(variables=['Disease'])

    print(result)

if __name__ == "__main__":
    test_bayesian()