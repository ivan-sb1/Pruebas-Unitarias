from mayor import es_mayor

def test_numero_distinto():
    assert es_mayor(2, 1) == True

def test_numero_igual():
    assert es_mayor(2, 2) == False

def test_numero_negativo():
    assert es_mayor(-2, 1) == False


