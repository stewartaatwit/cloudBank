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




create_table() 
create_transactions_table()

#starts server with Flask.
# debug is used for enabling helpful errors + automatic reloading when code changes
if __name__ == "__main__":
    app.run(debug=True)