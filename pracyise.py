from openpyxl import load_workbook,Workbook
import cv2
from deepface import DeepFace  as df
import os
import time as t
import calendar

   

def find_cell_by_value(value,path):
  
  wb = load_workbook(path)
  ws = wb.active
  for i in ws.iter_rows():
    for cell in i:
      if cell.value == value:
        return (cell.coordinate)

  
      
def match_img(img1,folder):
   for i in os.listdir(folder):
    image2 = os.path.join(folder,i)
    


    try:
     result = df.verify(img1,image2,enforce_detection=False,model_name = 'ArcFace')
     if result['verified'] == True:
        show_imag = cv2.imread(image2)
       
        cv2.imshow(i[:-4],show_imag)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        break
     
    
    except:
       print('image cannot found')
   return i[:-4]




def webcam():
 frame = cv2.VideoCapture(0)
 while True:
    ret , img = frame.read()
    if ret == True:
     img = cv2.flip(img,1)
     img = cv2.putText(img,'Press Q to take picture',(45,69),cv2.FONT_HERSHEY_COMPLEX,1.0,[0,0,255],1)
     cv2.imshow('web cam', img)
     
    if cv2.waitKey(1) & 0xFF == ord('q'):
     print('quitting')
     break
 frame.release()
 cv2.destroyAllWindows()
 return img
 




def excel_date(path):
    ws = load_workbook(path)
    wb = ws.active
    now = t.localtime()
  
    wb['A1'] = 'Student Name'
    lst = []
    month = now.tm_mon
    year = now.tm_year
    dt = t.strftime('%d')
    dt = int(dt)
    for i in range(1,dt):
        tim = t.time()-(i*86400)
        tim = t.strftime('%h-%d',t.localtime(tim))
        lst.append(tim)
    lst = lst[::-1]
    days  = calendar.monthrange(year,month)[1]
    for i in range(days):
        
        date = t.time()+(i*86400)
        date = t.strftime('%h-%d',t.localtime(date))
        lst.append(date)

    for col in range(days):
        wb.cell(row=1,column=col+2).value = lst[col]
       
    ws.save(path)
    




def fill_attendance(path,name):
    ws =load_workbook(path)
    wb = ws.active
    dt = find_cell_by_value(t.strftime('%h-%d'),path)
    nm =find_cell_by_value(name,path)
    n = dt[0]+nm[1]
    wb[n] = t.strftime('%H-%M')
    ws.save(path) 
  
  
  
  

  
  
  
  

