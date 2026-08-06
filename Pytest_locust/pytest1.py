import requests
# base_url = "https://jsonplaceholder.typicode.com"
base_url= "https://dummyjson.com"

def test_get():
    response= requests.get(f"{base_url}/users/5")
    assert response.status_code == 200
    data= response.json()
    print(data)

def test_post():
    payload={
        "title":"craftora", 
        "body": "testing POST request",
        "userId":5
    }
    response=requests.post(f"{base_url}/posts/add",json=payload)
    print("response: ",response.status_code)
    print("response: ",response.json())
    assert response.status_code == 201

def test_delete():
    response=requests.delete(f"{base_url}/posts/5")
    # assert response.status_code == 200
    assert response.status_code in (204,201,200)

    dat= response.json()
    print(dat)




