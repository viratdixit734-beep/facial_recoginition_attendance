from openpyxl import load_workbook
import cv2
from deepface import DeepFace  as df
import os
import time as t

def empty_cell(path,row):#find the empty cell of the particular row
  wb = load_workbook(path)
  ws = wb.active
  for col in range(1, 100):  # check first 100 columns
      cell = ws.cell(row, column=col)
      if cell.value is None:
        new_cell = cell.column_letter+str(row)
        
        break
  return new_cell    

def find_cell_by_value(value,path):#find cell no, after taking value
  
  wb = load_workbook(path)
  ws = wb.active
  for i in ws.iter_rows():
    for cell in i:
      if cell.value == value:
        return (cell.row)

  
      
def match_img(img1,folder):#match image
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
 

def add_in_excel(picture_name,time,date,path):
  wb = load_workbook(path)
  ws = wb.active
  cell_name = empty_cell(path,1)
  ws[cell_name] = date
  row = find_cell_by_value(picture_name,path)
  new = empty_cell(path,row)
  ws[new]= time


  wb.save(path)



  
  
  
  

