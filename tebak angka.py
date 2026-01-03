import random

while(True):   
    
    
    level = input("Masukkan level yang ingin anda pilih [mudah/normal/sulit] : ")
    while(level != "mudah" and level != "normal" and level != "sulit") :
        level = input("\nMaaf input yang anda masukkan salah. Silahkan coba lagi.\nMasukkan level yang ingin anda pilih [easy/medium/hard] : ") 
    
    
    if level == "mudah" :
        kesempatan = 5
        bilRandom = random.randint(1,30)
        
    elif level == "normal" : 
        kesempatan = 6 
        bilRandom = random.randint(1,65)
    elif level == "sulit" :
        kesempatan = 7 
        bilRandom = random.randint(1,100)
    
    print("level", level, "\nmudah 1-35, normal 1-65, sulit 1-100" "\nkesempatan menebak", kesempatan, "kali")
    
    
    #Looping tebak angka
    while (kesempatan >= 0):
        if kesempatan == 0 :
            print("Angkanya :", bilRandom)
            print("yah tebakan kamu salah:(")
            break
        else :
            print("kesempatan", kesempatan)
            tebak = int(input("Masukkan angka yang ingin di tebak :"))
            if tebak == bilRandom :
                print("hore selamat tebakkan kamu benar")
                break
            elif tebak > bilRandom : 
                print("angkanya dibawah", tebak)
                kesempatan -=1
            elif tebak < bilRandom :
                print("angkanya di atas", tebak)
                kesempatan -=1    
    
    #konfirmasi ulang
    ulang = input("\nmau Main Lagi? :")
    while( ulang != "mau" and ulang != "tidak") :
        ulang = input("\nMaaf input yang anda masukkan salah. Silahkan coba lagi.\nMau main lagi")
        
    if ulang == "mau" :
            print ("Silahkan main lagi.\n")
            
    elif ulang == "tidak" :
            print("Terima Kasih sudah bermain.\n")
            break 