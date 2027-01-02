# PROVJERI JSON JEDAN qp = 1
# Jedan JSON fajl, za 4 toka. Bez JOB, bez RU.
import json

qp = 1

def provjeri_jedan(f):
    try:
        json.loads(open(f, "rb").read())
        return None
    except Exception as e:
        return (f, str(e)[:80])