import requests

age = 15
sex = "F"


response = requests.get(f"http://127.0.0.1:8000/predict?age={age}&sex={sex}")
output = response.json()
print(output)

# The above code will send a GET request to the API endpoint with the specified age and
# sex api are in get way, put way, post way, delete way, patch way, head way, options way, trace way. The API will process the request and return a JSON response containing the predicted probability of having diabetes based on the input features.