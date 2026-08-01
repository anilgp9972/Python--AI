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
######################################### mini project 1  ###########################################
# pro1_url="https://randomuser.me/api/"
# response=requests.get(pro1_url)
# data=response.json()
# # print(data["results"][0])
# result=data["results"]
# print(result[0]["name"],result[0]["email"],result[0]["location"]["country"])

######################################### mini project 2   ###########################################
# url="https://official-joke-api.appspot.com/random_joke"
# response=requests.get(url)
# result=response.json()
# print(result)
# print(result["type"],result["setup"],result["punchline"])

######################################## mini project 3 ##############################################

url="https://jsonplaceholder.typicode.com/users"
response =requests.get(url)
print(response.json())

result=input("enter user name ")


def display_city(result):
    for check in response.json():
        if(result == check["username"]):
            print(check)


display_city(result)





