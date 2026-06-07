#Part E: System Information Challenge
import os
import platform
import sys

print("Operating System:", platform.system())
print("Current Username:", os.getlogin())
print("Current Working Directory:", os.getcwd())
print("Python Version:", sys.version)