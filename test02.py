#2


import datetime
from gtts import gTTS
import os
def generate_birthday_wish():
   
   name = input("กรุณากรอกชื่อของคุณ: ")

   now = datetime.datetime.now()
   days_th = ["จันทร์", "อังคาร", "พุธ", "พฤหัสบดี", "ศุกร์", "เสาร์", "อาทิตย์"]
   months_th = [
       "มกราคม", "กุมภาพันธ์", "มีนาคม", "เมษายน", "พฤษภาคม", "มิถุนายน",
       "กรกฎาคม", "สิงหาคม", "กันยายน", "ตุลาคม", "พฤศจิกายน", "ธันวาคม"
   ]
  
   day_name = days_th[now.weekday()]
   date_num = now.day
   month_name = months_th[now.month - 1]
   year_be = now.year + 543  
   hour = now.hour
   minute = now.minute

   text = (
       f"สวัสดีคุณ{name} วันนี้วัน{day_name}ที่ {date_num} {month_name} "
       f"ปีพุทธศักราช {year_be} ขณะนี้เวลา {hour} นาฬิกา {minute} นาที "
       f"วันนี้เป็นวันครบรอบวันเกิดของคุณ ขอให้คุณมีความสุขมากๆ นะครับ"
   )
   print("\nข้อความที่สังเคราะห์:")
   print(text)
   tts = gTTS(text=text, lang='th')

   filename = "birthday_wish.mp3"
   tts.save(filename)
   print(f"\nบันทึกไฟล์เสียงเรียบร้อยแล้ว: {filename}")

   os.system(f"start {filename}")
if __name__ == "__main__":
   generate_birthday_wish()
