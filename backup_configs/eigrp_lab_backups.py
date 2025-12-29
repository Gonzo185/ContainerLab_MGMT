#!/usr/bin/env python3

from netmiko import ConnectHandler
from datetime import datetime
import os
import re

# This is a comment to test out git diff

#host = input("Please enter hostnam or IP address: ")
user = "admin"
password = "admin"

R2 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.100",
    "username":user,
    "password":password,
}
R4 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.101",
    "username":user,
    "password":password,
}
R5 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.102",
    "username":user,
    "password":password,
}
R6 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.103",
    "username":user,
    "password":password,
}
R7 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.104",
    "username":user,
    "password":password,
}
Stub1 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.105",
    "username":user,
    "password":password,
}
Stub2 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.106",
    "username":user,
    "password":password,
}
R1 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.107",
    "username":user,
    "password":password,
}
R10 = {
    "device_type":"cisco_ios",
    "host":"172.20.20.108",
    "username":user,
    "password":password,
}

device_list = [R2, R4, R5, R6, R7, Stub1, Stub2, R1, R10]

for device in device_list:
    net_connect = ConnectHandler(**device)
    output = net_connect.send_command("show run")
    pattern = r"hostname ([\w-]*)"
    result = re.search(pattern, output)
    with open(f"/home/t3060368/automation/backup_configs/eigrp_lab/{result[1]}-Configs.txt", "w") as file:
        file.write(output)

time = datetime.now()
formatted = time.strftime('%m/%d/%y %H:%M:%S')

print("Your CML devices were backup up on " + formatted + ".")
