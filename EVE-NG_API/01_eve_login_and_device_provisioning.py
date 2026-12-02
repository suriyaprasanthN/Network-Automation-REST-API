import requests

login_url ='http://192.168.117.132/api/auth/login'
crl ='{"username":"admin","password":"eve","html5":"1"}'

login_data=requests.post(login_url,data=crl)
accept='application/json'
cookies =login_data.cookies
print(cookies)
