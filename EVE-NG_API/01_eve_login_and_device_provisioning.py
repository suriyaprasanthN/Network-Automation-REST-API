import requests
import json

def create_instance(total):
    login_url = 'http://192.168.117.132/api/auth/login'
    crl = '{"username":"admin","password":"eve","html5":"1"}'

    login = requests.post(url=login_url, data=crl)
    headers = {'Accept':'application/json'}
    cookies = login.cookies
    print(cookies)
    for i in range(1,total+1):

        iso_url ='http://192.168.117.132/api/labs/Netwok%20Automation/REST-API/LAB%201.unl/nodes'
        iso_data = {"template": "iol", "type": "iol", "count": "3", "image": "i86bi-linux-l3-adventerprisek9-15.4.2T.bin",
                    "name": f"R{i}", "icon": "Router-2D-Gen-White-S.svg", "nvram": "1024", "ram": "1024", "ethernet": "1",
                    "serial": "0", "config": "0", "delay": "0", "left": "365", "top": "200", "postfix": 0}
        iso_data=json.dumps(iso_data)
        crate_api = requests.post(url=iso_url,data=iso_data, cookies=cookies, headers= headers)
        response = crate_api.json()
        print(response)

total_instances=int(input("Enter the total number of Instances: "))
create_instance(total_instances)
