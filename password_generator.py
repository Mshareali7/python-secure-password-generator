import secrets
import string

def generate_secure_password(length=16):
    # دمج الأحرف الكبيرة والصغيرة والأرقام والرموز لضمان أعلى مستوى أمان
    characters = string.ascii_letters + string.digits + "!@#$%^&*()-_=+"
    password = ''.join(secrets.choice(characters) for _ in range(length))
    return password

print("=== نظام توليد كلمات المرور الآمنة للمؤسسات ===")
count = int(input("كم عدد كلمات المرور المطلوب توليدها؟ "))
length = int(input("أدخل طول كلمة المرور (مثلاً 16): "))

for i in range(1, count + 1):
    print(f"كلمة المرور #{i}: {generate_secure_password(length)}")
