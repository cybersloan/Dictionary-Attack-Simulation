# Dictionary Attack Simulation (Python)

**Author:** Jaden Sloan

## Overview
This is a Python script that demonstrates how a dictionary attack works in a safe and controlled environment.  
The script attempts to guess a locally stored password (`monkey321`) by trying each word from a wordlist file (`passwords.txt`).

⚠️ **Ethical Use Only:**  
This project is for **educational purposes** only.  
Do **not** use this against any real accounts, systems, or networks you do not own or have explicit permission to test.

## How It Works
- Stores a password locally in the script.
- Reads possible passwords from `passwords.txt`.
- Prints each attempt until the correct password is found.

## Wordlist Used
dog123
123456
qwerty
admin
guest
password123
password321
dog321
dog124
monkey123
monkey321 (correct)

## Requirements
- Python 3.x installed.

## Usage
```bash

Example Output
python dictionary_attack.py
[1] Trying: dog123
[2] Trying: 123456
[3] Trying: qwerty
[4] Trying: admin
[5] Trying: guest
[6] Trying: password123
[7] Trying: password321
[8] Trying: dog321
[9] Trying: dog124
[10] Trying: monkey123
[11] Trying: monkey321
Password found: monkey321
