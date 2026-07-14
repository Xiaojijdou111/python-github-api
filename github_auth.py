import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

url = "https://api.github.com/user"
print("=== 无Token请求 ===")
res_no_token = requests.get(url, verify=False)
print("状态码：", res_no_token.status_code)

print("\n=== 携带Token请求 ===")
headers = {
    "Authorization": "token 请填写你自己生成的GitHub个人访问Token"
}
res_with_token = requests.get(url, headers=headers, verify=False)
print("状态码：", res_with_token.status_code)
if res_with_token.status_code == 200:
    info = res_with_token.json()
    print("你的GitHub用户名：", info["login"])
