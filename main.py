"""
Phantom-handshake project
"""
import argparse
import csv
import netifaces
import netmiko
import nmap
import nornir
import napalm
import ncclient
import requests
import scapy
import subprocess
import yaml
from ntc_templates import parser

print("Phantom-handshake project")
print("""

  ____  _                       _   _               _     _                _
 |  _ \| |__   __ _ _ __   __ _| |_| |__   ___   __| | __| | ___  ___  ___| |__
 | |_) | '_ \ / _` | '_ \ / _` | __| '_ \ / _ \ / _` |/ _` |/ _ \/ __|/ __| '_ \
 |  __/| | | | (_| | | | | (_| | |_| | | | (_) | (_| | (_| |  __/\__ \ (__| | | |
 |_|   |_| |_|\__,_|_| |_|\__, |\__|_| |_|\___/ \__,_|\__,_|\___||___/\___|_| |_|


""")
print("Please enter the wifi you are connected to:")
print("""1/ eBfi@MMU
         2/ eBlines@MMU
         3/ eBline@MMU
         4/ eBfi@MMU IoT""")

def find_gateway():
      Interfaces = netifaces.interfaces()
      for inter in Interfaces:
           if inter == "wlan0":
                Addresses = netifaces.ifaddresses(inter)
                gws = netifaces.gateways()
                temp_list = list(gws['default'][netifaces.AF_INET])
                for item in temp_list:
                      print(item)
                return item

print("Gateway IP:", find_gateway())

def scan_network():
      nm = nmap.PortScanner()
      scanning_process = nm.scan(hosts="", arguments='-sn -v --osscan-guess -sT')
      print(scanning_process)

scan_network()