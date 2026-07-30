import requests


# url = "https://jsonplaceholder.typicode.com/users"
#
# response=requests.get(url)
#
# print(response.status_code)
# data=response.json()
# print(data[0]["name"])
#
# for user in data:
#     print(user["name"])

pro1_url="https://randomuser.me/api/"
response=requests.get(pro1_url)
data=response.json()
# print(data["results"][0])
result=data["results"]
print(result[0]["name"],result[0]["email"],result[0]["location"]["country"])
