import subprocess
import json
import webbrowser
import os
import time

# -----------------------------
# Step 1: Paths
# -----------------------------
jar_path = r"C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\dist\\eSignASPLibraryCLI.jar"
input_json_path = r"C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\Resources\\inputs\\getGatewayParam_Input.json"
output_json_path = r"C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\Resources\\outputs\\getGatewayParam_Output.json"

java_path = "java"

# -----------------------------
# Step 2: Execute Java CLI
# -----------------------------
print("Running Java CLI...")

classpath = (
    r"C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\dist\\eSignASPLibraryCLI.jar;"
    r"C:\\Users\\21387\\Downloads\\java-esign-CLI-sdk-main\\java-esign-CLI-sdk-main\\dist\\lib\\*"
)

cmd = [
    "java",
    "-jar",
    jar_path,
    "-method", "getGatewayParam",
    "-input", input_json_path,
    "-output", output_json_path
]

result = subprocess.run(
    cmd,
    capture_output=True,
    text=True
)

print("STDOUT:", result.stdout)
print("STDERR:", result.stderr)









# -----------------------------
# Step 3: Wait for output file
# -----------------------------
if not os.path.exists(output_json_path):
    print("Output JSON not created by CLI")
    exit(1)

# Small delay (Windows file flush issue)
time.sleep(1)

# -----------------------------
# Step 4: Read Output JSON
# -----------------------------
with open(output_json_path, "r", encoding="utf-8") as f:
    output_data = json.load(f)

gateway_param = output_data["gatewayParameter"]
redirect_url = output_data.get(
    "redirectURL",
    "https://authenticate.sandbox.emudhra.com/index.jsp"
)

final_url = f"{redirect_url}?txnref={gateway_param}"
webbrowser.open(final_url)
