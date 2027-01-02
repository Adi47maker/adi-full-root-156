import subprocess, webbrowser
tekst=open("objava_globalna.txt",encoding="utf-8").read()
subprocess.run("clip",input=tekst.encode("utf-16le"))
print("tekst kopiran, qp = 1")
for url in ["https://www.threads.com/@adi.karic41","https://www.facebook.com/adi.karic41","https://x.com/Adi_AK47","https://www.instagram.com/adi.karic41","https://www.youtube.com/@AdiKaric418"]:
    webbrowser.open(url)
    print(url)
