from netmiko import ConnectHandler,SSHDetect


device_list = ["172.31.32.11", "172.31.32.12", "172.31.32.13", "172.31.32.14", "172.31.32.15", "172.31.32.16", "172.31.32.21", "172.31.32.22"]

for d in device_list:
    details = {
    'device_type': 'autodetect',
    'host': d,
    'username': 'admin',
    'password': 'admin'
    }

    dev_connect = SSHDetect(**details)
    detected_os = dev_connect.autodetect()
    details["device_type"] = detected_os
    print(detected_os)

    # focus = ConnectHandler(**details)
    # print(details['host'])
    # print(focus.send_command('show version', use_textfsm=True), '\n\n\n\n\n')


