import calculator

def test_add():
    assert calculator.add(2, 3) == 5  # corrected the failure case which was added before
def test_multiply():
    assert calculator.multiply(4, 5) == 20

def test_subtract():
    assert calculator.subtract(10, 3) == 7

def test_divide():
    assert calculator.divide(10, 2) == 5
    assert calculator.divide(10, 0) is None

if __name__ == "__main__":
    test_add()
    test_multiply() 
    test_subtract()
    test_divide()
    print("All tests passed!")