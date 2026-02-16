# CS-3090-Password-Checker
Password checker script for CS 3090 Block Project 2


**What the program does: **
the script pwcheck.py can be used to check the strength of the password you input, give it a score, and suggest improvements. 

**How to run the program: **
1. Make sure Python 3 is installed on your machine
2. Download source file pwcheck.py
3. Navigate to the file in your terminal, and type python3 pwcheck.py
4. Input your password, see feedback from program

**Limitations: **
1. Robustness of PW checking; there are lots of contingencies that are not considered by this program. This is a basic password checker to screen the weakest of passwords
2. Context unaware: a password that is based on other information about the password creator is not considered.
3. No UI layer: hard to use for someone not familiar with python scripting

**Ethical considerations: **
1. Never store the passwords this program intakes. There is not password storage going on.
2. Transparency: the program is open source and it's intended to be transparent about what criteria your password is judged upon.
3. False sense of security: as stated earlier, this is a _simple_ password checker. You should consult other additional opinions on whether your password is strong or not.
