import pracyise as p#a module built by me got code in pracyise.oy
import time as t

excel_path = '/home/virat/Documents/attendance.xlsx'
path = '/home/virat/images/'

date = t.strftime('%h-%m')


img = p.webcam()
match = p.match_img(img,path)
time = t.strftime('%H-%M')

print(match)

p.add_in_excel(match,time,date,excel_path)
print('all work done')



