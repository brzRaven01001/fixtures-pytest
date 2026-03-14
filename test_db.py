def test_db_consulta_um(db_connection):
    assert db_connection == "Conexão Global Estabelecida"

def test_db_consulta_dois(db_connection):
    assert "Global" in db_connection