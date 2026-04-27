import os 
import CRUD as crud

if __name__ == "__main__" :
     sistem_operasi = os.name
     match sistem_operasi:
        case "posix" : os.system("clear")
        case "nt" : os.system("cls")
print("SELAMAT DATANG DI PROGRAM")
print("DATABASE PERPUSTAKAAN")
print("===========================")
crud.init_console()

while True:
    match sistem_operasi:
        case "posix" : os.system("clear")
        case "nt" : os.system("cls")

    print("SELAMAT DATANG DI PROGRAM")
    print("DATABASE PERPUSTAKAAN")
    print("===========================")

    print("1. Read Data")
    print("2. Create Data")
    print("3. Update Data")
    print("4. Delete Data")

    user= input("Masukkan opsi:")
    print("=============================")
    match user :
        case "1": print("Read Data")
        case "2" : print("Create Data")
        case "3" : print("Updata Data")
        case "4" : print("Delete Data")
    print("==============================")

    istrue= input("Apakah Selesai (Y/N)?")
    if istrue == "Y" or istrue == "y":
        break


