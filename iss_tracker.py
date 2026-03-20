<<<<<<< HEAD
import requests

ISS_API_URL = "http://api.open-notify.org/iss-now.json"

def get_iss_position():
    """Fetch the current position of the ISS."""

    response = requests.get(ISS_API_URL)
    data = response.json()

    latitude = data["iss_position"]["latitude"]
    longitude = data["iss_position"]["longitude"]
    timestamp = data["timestamp"]

=======
import requests # importing the requests library to make HTTP requests
 
ISS_API_URL = "http://api.open-notify.org/iss-now.json" # REQUESITNG FROM THE API TO GET THE CURRENT LOCATION OF THE ISS
 
 
def get_iss_position():
    

    response = requests.get(ISS_API_URL) # send request to url live browser,
    data = response.json()                 # converts raw data into python dictionary 
    



    latitude = data["iss_position"]["latitude"]  # latitude from API
    longitude = data["iss_position"]["longitude"]  # longitude from API
    timestamp = data["timestamp"] # get the time stamp 
      
      
>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
    return {
        "latitude": latitude,
        "longitude": longitude,
        "timestamp": timestamp,
    }

<<<<<<< HEAD
if __name__ == "__main__":
    position = get_iss_position()
    print(position)
=======

if __name__ == "__main__":
    position = get_iss_position()
    print(position)



>>>>>>> e50c5fb41f0f10e08513c4f46848a477f2686362
