print ("เริ่มโปรแกรม") # print = แสดงผล
print ("คำนวณรายรับรายจ่าย")
print ("จบ")

income = 1500 # income เก็บยอดเงินรายได้
expense = 700 # expense เก็บยอดเงินรายจ่าย
balance = income - expense # คำนวณหายอดคงเหลือ
print ("ยอดคงเหลือ : ",balance)

quantity = 3 # ตัวเลขจำนวนเต็ม int
price = 35.50 # ตัวเลขจำนวนจริง float
store = "BPG" # อักขระ str
#Boolean เท็จและจริง
# เครื่องหมายในการคำนวณ + - * /

total1 = 100 + 20 / 2 * 4
total2 = (100 + 20) * 2
print (total1)
print (total2)

income = float(input("รายรับ : ")) # input รับค่าจากผู้ใช้ ถ้าไม่กำหนด int หรือ float จะเป็น str
i = income / 7
print ("ยอดคงเหลือ :",i,"บาท")
print (f"ยอดคงเหลือ : {i:,.2f} บาท ") #f-string ใช้แสดงผล และกำหนกตำแหน่งทศนิยม