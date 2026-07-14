import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://api.github.com/users/microsoft"
resp = requests.get(url, verify=False)
if resp.status_code == 200:
    data = resp.json()
    print(f"microsoft 粉丝数量：{data['followers']}")
else:
    print(f"请求失败，状态码：{resp.status_code}")
