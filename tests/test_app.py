import pytest
from app import app
#from [file name} import ]variable]
#create a test client for the Flask app
#this test client allows us to make requests to the Flask app without running a live server
#get a response from the endpoint we are testing
#assert successful response status code and content

def test_health_check():
    test_var = app.test_client()
    response = test_var.get('/api/health')

    #check whether the response status code is 200, if not, my test failed
    assert response.status_code ==200

    #check wether the response contains the right message
    assert response.json["status"] == "CloudBank is running!"

def test_create_account():
    test_var = app.test_client()
    response = test_var.post('/api/accounts', json = {"customer_name": "Test Customer"})

    #test for successful create
    assert response.status_code == 201
    assert response.json["message"] == "Account created successfully"
    assert response.json["customer_name"] == "Test Customer"
    #check if the account_id key exists in the response
    assert "account_id" in response.json 
    #if the account id exist, is it an integer
    assert isinstance(response.json["account_id"], int)

    #check if the id produces an actual row in the database
    test_account_id =response.json["account_id"]
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM accounts WHERE id= ?", (test_account_id,))
    #get the first row of the result
    account = cursor.fetchone() 
    conn.close()

    #test if the account exists 
    assert account is not None
    assert account["id"] == test_account_id
    assert account["customer_name"] == "Test Customer"


