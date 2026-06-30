from netmiko import ConnectHandler
import yaml
from datetime import datetime
import os

with open('devices.yaml', 'r') as file:
    config = yaml.safe_load(file)

devices = config['devices']

if not os.path.exists('backups'):
    os.makedirs('backups')

today = datetime.now().strftime('%Y-%m-%d')

for device in devices:
    print(f"Povezujem se na {device['name']} ({device['ip']})...")
    
    try:
        connection = ConnectHandler(
            device_type=device['device_type'],
            ip=device['ip'],
            username=device['username'],
            password=device['password']
        )
        
        output = connection.send_command('show running-config')
        
        filename = f"backups/{device['name']}_{today}.txt"
        with open(filename, 'w') as f:
            f.write(output)
        
        print(f"Uspešno sačuvano: {filename}")
        
        connection.disconnect()
        
    except Exception as e:
        print(f"Greška kod {device['name']}: {e}")

print("Backup završen!")