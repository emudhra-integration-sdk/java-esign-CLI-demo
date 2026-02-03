import os
import json
import base64
import cgi

BASE_PATH ="C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\Resources\\"

try:
    # Read POST data
    form = cgi.FieldStorage()
    txnref_encoded = form.getvalue("txnref")

    if not txnref_encoded:
        raise Exception("txnref not received")

    # Decode txnref (base64 and split by |)
    postData = base64.b64decode(txnref_encoded).decode("utf-8")
    postData = postData.split("|")[0]

    # Read getSignedPdf output
    with open(BASE_PATH + "outputs\\getSignedPdf_Output.json", "r") as f:
        json_data = json.load(f)

    # Output JSON (same as echo json_encode)
    print("Content-Type: text/html\n")
    print(json.dumps(json_data))
    print(f"<h4>Transaction Id: {postData}</h4><br/>")

    if json_data.get("transactionID") == postData:
        if json_data.get("status") == 1:
            print("<h4>eSign Status: Success</h4><br/>")
        else:
            print("<h4>eSign Status: Failure</h4><br/>")

except Exception as e:
    print("Content-Type: text/html\n")
    print(str(e))
