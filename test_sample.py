def test_passing():
    assert 1 + 1 == 2

def test_deliberate_failure():
    assert 1 + 1 == 3, "Intentional failure to verify JUnit reporting"