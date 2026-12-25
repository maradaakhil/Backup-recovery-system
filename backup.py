import os
import tarfile
import shutil

os.makedirs("source",exist_ok=True) #creates directories
os.makedirs("backup",exist_ok=True)
os.makedirs("logs",exist_ok=True)
print("Backup and Recovery System")

with open("source/Company1.txt","w") as file:            #Create files
    file.write("Name:Akhil,Company Name:L&T EPS")
print("Sample files created.")

with tarfile.open("backup/backup.tar.gz","w:gz") as archive:             #compressed backup
    archive.add("source",arcname="source")
print("Backup Completed")

with tarfile.open("backup/backup.tar.gz","r:gz") as archive:             #verify backup    
     print("Backup contents:",archive.getnames())                   

shutil.rmtree("source")            #delete wantedely
print("original files deleted")

with tarfile.open("backup/backup.tar.gz","r:gz") as archive:            #restore files
     archive.extractall(path=".",filter="data")
print("recovery completed")

print("\n restored files")           #verify restored files

for filename in os.listdir("source"):
    print(filename)

    with open(os.path.join("source",filename),"r") as file:
            print(file.read())
print("completed")
