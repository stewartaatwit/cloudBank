# handling incoming requests
from flask import Flask, request

#Flash is a class from the flash library
#will aid in creating application
#request lets us access info sent by client

from database import create_table, create_transactions_table, get_connection
#creating a Flask instance,
app = Flask (__name__)



#handles a get request, creating an endpoint
@app.route("/api/health", methods=["GET"])
def health_check():
    return {"status": "CloudBank is running!"}

@app.route("/api/accounts", methods= ["POST"])
#creates a new account in the database
def create_account():
    #collects extracted data from json body of req
    data = request.get_json()

    #check if user enters empty data-- not data = empty
    if not data or not data.get("customer_name"):
        return {"error": "Customer name is required"}, 400

    #open database connection
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO accounts (customer_name, balance) VALUES(?, ?)",
        (data["customer_name"], 0)
    )
    conn.commit()
    return {
    "message": "Account created successfully",
    "account_id": cursor.lastrowid,
    "customer_name": data["customer_name"]
}
    conn.close()

@app.route("/api/accounts/<int:account_id>", methods=["GET"])
def account_retrieval(account_id):
    #always get the connection to the database and a cursor to execute SQL queries
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id, customer_name, balance FROM accounts WHERE id= ?",
                    (account_id,)
    )
    #retrieve the row of the result, returns a tuple with the matching records
    account = cursor.fetchone()

    if account is None:
        conn.close()
        return {"error": "Account not found"}, 404

#create a dictionary to hold account data from tuple (id, clientname, balance)
    account_data= {
        "id" : account[0],
        "customer_name" : account[1],
        "balance" : account[2]
    }

    conn.close()
    return account_data

@app.route("/api/accounts/<int:account_id>/deposit", methods=["POST"])
def deposit(account_id):
    #need to get the data from the request body, in json format
    #in dictionary format
    data = request.get_json() 

    #if data is empty or if the key word amount is not in the dictionary
    if data is None or "amount" not in data:
        return {"error": "Amount is required"}, 400

    amount = data["amount"]

    #if the amount is not an int or float OR if its a boolean value
    #python treats booleans as a subclass for ints so we would want to check and exclude this
    if not isinstance(amount, (int, float)) or isinstance(amount,bool):
        return {"error": "Deposit amount must be a valid number"}, 400

    if amount<=0:
        return{"error": "Deposit amount must be greater than zero"}, 400
        #get connection from database
    conn= get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT id FROM accounts WHERE id =?", (account_id,)  )
        
        #fetch the result which will be a tuple
    account = cursor.fetchone()

    #if account does not exist, close the connection
    if account is None:
        conn.close()
        return {"error" : "Account not found"}, 404

        #continue with valide account

    cursor.execute("UPDATE accounts SET balance = balance + ? WHERE id = ?", (amount, account_id)
                                                                                  )

        #save these changes permanently to the database
    conn.commit()

        #having a record of the transaction is important for tracking and auditing purposes
    cursor.execute(

        "INSERT INTO transactions (account_id, transaction_type, amount) VALUES (?,?,?)", (account_id, "deposit", amount))

    conn.commit()
        #show balance after deposit
    cursor.execute("SELECT balance FROM accounts WHERE id = ?", (account_id,))

        #tuple is returned, we want the first element of it which is the balance
    updated_balance = cursor.fetchone()[0]

    conn.close()

        #after we have deposited everything, we need to send back a confirmation
    success_message= "Deposit successful, balance is updated"

    response = {

       "success_msg": success_message,
       "account_id": account_id,
       "updated_balance": updated_balance
        }


    return response, 200
@app.route("/api/accounts/<int:account_id>/withdraw", methods= ["POST"])
def withdraw(account_id):
    data =request.get_json()
    if data is None or "amount" not in data:
        return {"error": "Amount is required"}

        




create_table() 
create_transactions_table()



#starts server with Flask.
# debug is used for enabling helpful errors + automatic reloading when code changes
if __name__ == "__main__":
    app.run(debug=True)