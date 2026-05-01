from netmiko import ConnectHandler
import re

loopbacks = ['1.1.1.1', '2.2.2.2']

for address in loopbacks:
	device = {
'device_type':'cisco_ios_telnet',
'ip':address,
'username':'admin',
'password':'admin',
'secret':'admin',
'port':'23'
}	
	node = ConnectHandler(**device)
	commanded = node.send_command('show ip bgp summary') 
	neighbour = re.findall(r'\d+.\d+.\d+.\d+', commanded)
	nei_detail = re.search(r'Last read.*', node.send_command('sh ip bgp neighbors '+str(neighbour[1])))
	output = "Neighbor: "+ str(neighbour[1]) + "\n" + nei_detail.group(0)
	print(output, '\n\n\n')
