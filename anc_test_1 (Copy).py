from netmiko import ConnectHandler


device_list = ["172.31.32.11", "172.31.32.12", "172.31.32.13", "172.31.32.14", "172.31.32.15", "172.31.32.16", "172.31.32.21", "172.31.32.22"]

for d in device_list:
    details = {
    'device_type': 'cisco_ios',
    'host': d,
    'username': 'admin',
    'password': 'admin'
    }

    focus = ConnectHandler(**details)
    print(details['host'])
    print(focus.send_command('show version', use_textfsm=True), '\n\n\n\n\n')


