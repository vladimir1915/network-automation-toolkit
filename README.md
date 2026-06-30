# Network Automation Toolkit

Python skripte za automatizaciju upravljanja Cisco mrežnim uređajima koristeći Netmiko biblioteku.

## Šta projekat radi

- **backup_configs.py** — automatski izvlači i čuva running-config sa svih uređaja
- **check_interfaces.py** — proverava status interfejsa (up/down) na svim uređajima

## Tehnologije

- Python 3
- Netmiko (SSH konekcija na mrežne uređaje)
- PyYAML (učitavanje konfiguracije uređaja)

## Kako koristiti

1. Klonirati repozitorijum
2. Instalirati biblioteke: `pip install -r requirements.txt`
3. Kopirati `devices.yaml.example` u `devices.yaml` i uneti svoje podatke o uređajima
4. Pokrenuti: `python backup_configs.py`

## Topologija testnog lab okruženja

(Ovde ćeš kasnije dodati sliku svoje lab topologije)

## Autor

Vladimir Potezica