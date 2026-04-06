


images = input('Enter the path of the image folder')
excel = input('Enter the path of the excel file')

choice = input('Do you want to \nSetup the file : s\nGive Atendance :a').lower()

if choice == 's':
    p.excel_date(excel)
if choice == 'a':
    img = p.webcam()
    name = p.match_img(img,images)
    p.fill_attendance(excel,name)
   


