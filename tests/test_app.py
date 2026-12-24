import pytest
from app import app
#from [file name} import ]variable]

def test_health_check():
    test_var = app.test_client()
    response = test_var.get('/api/health')

    #check whether the response status code is 200, if not, my test failed
    assert response.status_code ==200

    #check wether the response contains the right message
    assert response.json["status"] == "CloudBank is running!"
