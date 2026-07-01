import os
import shutil

i = input("you want to move all images in .jpg format yes/no :- ")
print("--- Image Mover ---")
if i.lower() == "yes":
    target_folder = "images"
    
    # Agar folder nahi hai toh banao
    if not os.path.exists(target_folder):
        os.makedirs(target_folder)
    
    # Saari files ki list 
    files = os.listdir(".")
    
    # Loop chalakar ek ek file check karo
    for f in files:
        # Bilkul basic string slicing se check karo ki end me .jpg hai ya nahi
        if f[-4:] == ".jpg" or f[-4:] == ".JPG":
            shutil.move(f, target_folder + "/" + f)
            print(f + " ko move kar diya")
    
    print("Saari photo move ho gayi!")
else:
    print("Thanks if you need run code Again")