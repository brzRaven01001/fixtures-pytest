import os
import pytest

@pytest.fixture
def log_file():
    filename = "test_log.txt"
    file_obj = open(filename, "w")
    
    yield file_obj
    
    file_obj.close()
    if os.path.exists(filename):
        os.remove(filename)

def test_escrita_log(log_file):
    log_file.write("Teste de log")
    
    assert not log_file.closed