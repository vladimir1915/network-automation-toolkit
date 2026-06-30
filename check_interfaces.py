from netmiko import ConnectHandler
import yaml

with open('devices.yaml', 'r') as file:
    config = yaml.safe_load(file)

devices = config['devices']

for device in devices:
    print(f"\n=== {device['name']} ({device['ip']}) ===")
    
    try:
        connection = ConnectHandler(
            device_type=device['device_type'],
            ip=device['ip'],
            username=device['username'],
            password=device['password']
        )
        
        output = connection.send_command('show ip interface brief')
        print(output)
        
        connection.disconnect()
        
    except Exception as e:
        print(f"Greška kod {device['name']}: {e}")