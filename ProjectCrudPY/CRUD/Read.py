from . import Operasi
def init_read():
    data_Read = Operasi.read()
    index= "No"
    judul = "Judul"
    penulis= "Penulis"
    tahun= "Tahun"

    # Header
    print("\n"+"="*110)
    print(f"{index:10} |{judul:40} | {penulis:40} | {tahun:5}")
    print("-"*110)
    # isinya
    for index,data in enumerate(data_Read):
        data_break= data.split(",")
        pk = data_break[0]
        date_Add= data_break[1]
        penulis = data_break[2]
        judul = data_break[3]
        tahun = data_break[4]
        print(f"{index+1:10} |{judul:.40} | {penulis:.40} | {tahun:4}", end="")
    # footer
    print("\n"+"="*110+"\n")
  


