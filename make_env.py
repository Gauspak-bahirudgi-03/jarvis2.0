import os
import subprocess
import sys
import shutil

venv_name = "myjarvisenv"

# Check if running inside the same venv
if sys.prefix.endswith(venv_name):
    print(f"[!] You are running inside {venv_name}, cannot delete it.")
    print("👉 Run this script with your global python instead.")
    sys.exit(1)

# Delete old venv if exists
if os.path.exists(venv_name):
    print(f"[!] Removing existing {venv_name} folder...")
    shutil.rmtree(venv_name)

# Step 1: Create virtual environment
print(f"[+] Creating virtual environment: {venv_name}")
subprocess.run([sys.executable, "-m", "venv", venv_name], check=True)

# Step 2: Export current packages
print("[+] Exporting installed packages...")
with open("requirements.txt", "w") as f:
    subprocess.run([sys.executable, "-m", "pip", "freeze"], stdout=f, check=True)

# Step 3: Install packages inside venv
print("[+] Installing packages into virtual environment...")

if os.name == "nt":  # Windows
    pip_path = os.path.join(venv_name, "Scripts", "pip.exe")
else:  # Linux/Mac
    pip_path = os.path.join(venv_name, "bin", "pip")

subprocess.run([pip_path, "install", "-r", "requirements.txt"], check=True)

print("\n✅ Done! Your virtual environment is ready.")
if os.name == "nt":
    print(f"👉 To activate it:\n   {venv_name}\\Scripts\\activate")
else:
    print(f"👉 To activate it:\n   source {venv_name}/bin/activate")
