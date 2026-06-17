import socket
import requests as rq
from bs4 import BeautifulSoup

def convert_currency(amount, from_curr, to_curr):
    url="https://nbg.gov.ge/monetary-policy/currency"
    res=rq.get(url)
    bs=BeautifulSoup(res.content, "html.parser")
    
    ans=bs.select("div.mt-3-4>div")

    from_rate=1.0 if from_curr=="GEL" else None
    to_rate=1.0 if to_curr=="GEL" else None
    
    
    for i in ans:
        text=i.get_text(separator=" ").strip() 
        words=text.split()
        
        if not words:
            continue
            
       
        if words[0].startswith(from_curr):
            from_rate=float(words[-2])
        if words[0].startswith(to_curr):
            to_rate=float(words[-2])

    
    if from_rate and to_rate:
        result=(amount * from_rate) / to_rate
        return f"{amount} {from_curr}={result:.2f} {to_curr}"
    else:
        return "შეცდომა: ვალუტა ვერ მოიძებნა!"


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 12345))
server.listen(1)
print("სერვერი ისმენს....")

while True:
    client, addr=server.accept()
    data=client.recv(1024).decode('utf-8').strip()
    
    try:
        
        parts=data.split()
        val=float(parts[0])
        f_curr=parts[1].upper()
        t_curr=parts[2].upper()
        
        response=convert_currency(val, f_curr, t_curr)
    except:
        response="გამოიყენეთ ფორმატი: 10 USD EUR"
        
    client.send(response.encode('utf-8'))
    client.close()