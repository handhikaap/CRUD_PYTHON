from . import Operasi
DB_NAME= "data.txt"
TEMPLATE = {
   "pk" :"xxxxxx",
   "date_add" :"yyyy-mm-dd",
   "judul" : 225*" ",
   "penulis" : 225*" ",
   "tahun" : "yyyy"
}
def init_console():
   try :
      with open(DB_NAME,"r") as file:
        file.read()
   except:
      print(f"database tidak di temukan silahkan buat yang baru")
      Operasi.createfirst_data()