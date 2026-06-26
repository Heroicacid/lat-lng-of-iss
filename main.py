"""tracking the location of ISS"""

#use this library to make requests to APIs
import requests
from datetime import datetime

MY_LAT= 35.689198
MY_LNG= 51.388973

# #get the data from API endpoint(location)
# #capture the data from the API endpoint using a var called response
# response = requests.get(url="http://api.open-notify.org/iss-now.json")
# # if response.status_code == 404:
# #     raise Exception("That resource doesn't exist")
# # elif response.status_code == 200:
# #     raise Exception("You are not authorized to access the data")
# #INSTEAD OF RAISING EXCEPTIONS OURSELVES, WE CAN:
# #it'll raise the exception itself
# response.raise_for_status()
#
# #getting the actual data from this API
# #the data we got is json(dict like) so we can use it like dicts
# data = response.json()["iss_position"]
# longitude = response.json()["iss_position"]["longitude"]
# latitude = response.json()["iss_position"]["latitude"]
# iss_pos = (longitude, latitude)
# print(iss_pos)

#seeing the iss in bright daylight is impossible so we have to be sure it's dark enough

parameters = {
    "lat": MY_LAT,
    "lng": MY_LNG,
    "formatted": 0,
}
response = requests.get(url= "https://api.sunrise-sunset.org/json", params= parameters)
response.raise_for_status()
data = response.json()
sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0]
sunset = data["results"]["sunset"].split("T")[1].split(":")[0]

#***
# print(sunrise.split("T")[1].split(":")[0])
#you could also write:
#sunrise = data["results"]["sunrise"].split("T")[1].split(":")[0] BOTH FOR SUNRISE AND SUNSET.
#I use the second form so the print functions is better distinguished
print(sunrise)
print(sunset)

time_now = datetime.now()

#the hour() just gives us the hour of current time
print(time_now.hour)

#if you compare the two timeframes you got using for time_now and sunset (or sunrise) you can see they are separated
#using a T. we are going to split the text and compare the hour section of the two texts(timeframes) using split() func.
#the split functions returns a list of the two separated parts. so we can use it as a list.
#then we split the second part using :. look for what's common in the text so you can cleanly split the string.
