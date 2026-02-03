import os
import json
import subprocess
import base64
import urllib.parse

# ---------------- PATHS ----------------
CLI_ROOT = r"C:\Users\21387\Downloads\java-esign-CLI-sdk-main\java-esign-CLI-sdk-main"
RESOURCES = os.path.join(CLI_ROOT, "Resources")

JAR_PATH = os.path.join(CLI_ROOT, "dist", "eSignASPLibraryCLI.jar")

GW_OUTPUT = os.path.join(RESOURCES, "outputs", "getGatewayParam_Output.json")
TXN_INPUT = os.path.join(RESOURCES, "inputs", "getTransactionStatus_Input.json")
TXN_OUTPUT = os.path.join(RESOURCES, "outputs", "getTransactionStatus_Output.json")

SIGNED_INPUT = os.path.join(RESOURCES, "inputs", "getSignedPdf_Input.json")
SIGNED_OUTPUT = os.path.join(RESOURCES, "outputs", "getSignedPdf_Output.json")

SIGNED_PDF_DIR = os.path.join(RESOURCES, "outputs", "SignedPDFs")

try:
    # --------------------------------------------------
    # 1. Read getGatewayParam output
    # --------------------------------------------------
    with open(GW_OUTPUT, "r") as f:
        gateway = json.load(f)

    transaction_id = gateway["transactionID"]
    pre_signed_file = gateway["preSignedTempFile"]

    # --------------------------------------------------
    # 2. Update getTransactionStatus_Input.json
    # --------------------------------------------------
    with open(TXN_INPUT, "r") as f:
        txn_input = json.load(f)

    txn_input["transactionID"] = transaction_id

    with open(TXN_INPUT, "w") as f:
        json.dump(txn_input, f, indent=4)

    # --------------------------------------------------
    # 3. Call getTransactionStatus
    # --------------------------------------------------
    subprocess.run(
        [
            "java",
            "-jar", JAR_PATH,
            "-method", "getTransactionStatus",
            "-input", TXN_INPUT,
            "-output", TXN_OUTPUT
        ],
        cwd=CLI_ROOT,
        check=True
    )

    # --------------------------------------------------
    # 4. Read Transaction Status Output
    # --------------------------------------------------
    with open(TXN_OUTPUT, "r") as f:
        txn_output = json.load(f)

    response_xml = txn_output["responseXML"]

    # --------------------------------------------------
    # 5. Update getSignedPdf_Input.json
    # --------------------------------------------------
    with open(SIGNED_INPUT, "r") as f:
        signed_input = json.load(f)

    signed_input["responseXML"] = response_xml
    signed_input["preSignedTempFile"] = pre_signed_file

    with open(SIGNED_INPUT, "w") as f:
        json.dump(signed_input, f, indent=4)

    # --------------------------------------------------
    # 6. Call getSignedPdf
    # --------------------------------------------------
    subprocess.run(
        [
            "java",
            "-jar", JAR_PATH,
            "-method", "getSignedPdf",
            "-input", SIGNED_INPUT,
            "-output", SIGNED_OUTPUT
        ],
        cwd=CLI_ROOT,
        check=True
    )

    # --------------------------------------------------
    # 7. Save signed PDFs
    # --------------------------------------------------
    with open(SIGNED_OUTPUT, "r") as f:
        output = json.load(f)

    os.makedirs(SIGNED_PDF_DIR, exist_ok=True)

    for doc in output.get("returnValues", []):
        if doc.get("status") == 1:
            pdf_path = os.path.join(
                SIGNED_PDF_DIR,
                f"{output['transactionID']}_{doc['docId']}.pdf"
            )
            pdf_bytes = base64.b64decode(
                urllib.parse.unquote(doc["signedDocument"])
            )
            with open(pdf_path, "wb") as pf:
                pf.write(pdf_bytes)

    print("Transaction ID :", output["transactionID"])
    print("eSign Status   : SUCCESS")
    print("Signed PDFs    :", SIGNED_PDF_DIR)

except Exception as e:
    print("ERROR:", e)
