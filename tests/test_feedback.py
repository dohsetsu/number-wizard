from wizard import feedback

def test_low():
    assert feedback(secret=10, guess=5) == "low"

def test_high():
    assert feedback(secret=10, guess=15) == "high"

def test_correct():
    assert feedback(secret=10, guess=10) == "correct"
