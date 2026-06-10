cypher = "ZW PPL NREK KF CVRIE DFIV RSFLK TIPGKFXIRGYP Z IVTFDDVEU RE FECZEV TFLIJV ZEJKILTKVU SP GIFWVJJFI URE SPEVY WIFD JKREWFJU LEZMV IJZKP ALJK JVRITY TIPGKFXIRGYP RK TFLIJVIR.FIX"

for i in range(25):
    plaintext = ""
    for c in cypher:
        if c.isalpha():
            c = chr((ord(c.lower()) - ord('a') + i) % 26 + ord('a'))
        plaintext += c
    print(plaintext)