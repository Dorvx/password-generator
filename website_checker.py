import requests


while True :
    url = input("Entre website (Press 'q' to exit) : ")
    if url == "q":
        print("Thank you for using me")
        break
    else :
        if url.startswith("https:/") or url.startswith("http://"):
            try:
                request = requests.get(url)
                if request.status_code == 200 :
                    print("Website is working")
        
                else:
                    print(f"Website has a problem {request.status_code}")
            except:
                print("Website is down")
        else:
            print ('Please start the url to "https://" or "http://" ' )
       
            
