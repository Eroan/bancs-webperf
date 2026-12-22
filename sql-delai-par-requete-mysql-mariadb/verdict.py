import re
import sys
duree, message = float(sys.argv[2]) - float(sys.argv[1]), sys.argv[3]
if "ERROR" in message and not re.search(r"ERROR (3024|1969)", message):
    print("refusée")
elif duree < 3:
    print("coupée avant 3 s")
else:
    print("non coupée (arrêtée par le banc à 8 s)" if duree > 7.5 else "terminée entre 3 et 7,5 s")
