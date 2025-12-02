# PyRat-Fuzzer
Fuzzer written in python to brute force [PyRat room on THM](https://tryhackme.com/room/pyrat). This fuzzer is used to solve the part of the problem related to `Exploring possible endpoints using a custom script, ... exploration by fuzzing passwords. The script unveils a password,...`

I built the original script as `brute-force-endpoint.py` then went back and adjusted it to work on the admin login. Since I went that route I've lost the original endpoint brute force script, but was able to recreate using the advanced code insite of `brute-force.py`.

`brute-force-endpoint.py` is used to bruteforce the login page on telnet.

`brute-force.py` is used to brute force the admin password on the admin login.
