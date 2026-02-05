import requests
import json

BASE_URL = "http://127.0.0.1:8000/api"

def test_login():
    """تست لاگین و دریافت توکن"""
    print("\n📌 تست لاگین...")
    url = f"{BASE_URL}/accounts/login/"  # ✅ تغییر از /login/ به /accounts/login/
    data = {
        "username": "test_user",
        "password": "test123"
    }
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    
    response = requests.post(url, json=data, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        token = response.json().get('token')
        print(f"✅ توکن دریافت شد: {token}")
        return token
    else:
        print(f"❌ خطا: {response.text}")
        return None

def test_create_letter(token):
    """تست ساخت نامه جدید"""
    print("\n📌 تست ساخت نامه...")
    url = f"{BASE_URL}/letters/"
    headers = {
        "Authorization": f"Token {token}",
        "Content-Type": "application/json"
    }
    data = {
        "subject": "نامه تستی شماره 2",
        "body": "این یک نامه تستی برای بررسی APIهای جدید است.",
        "receiver": 2
    }
    
    response = requests.post(url, json=data, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 201:
        letter = response.json()
        print(f"✅ نامه ساخته شد با ID: {letter['id']}")
        return letter['id']
    else:
        print(f"❌ خطا: {response.text}")
        return None

def test_list_letters(token):
    """تست لیست کردن نامه‌ها"""
    print("\n📌 تست لیست نامه‌ها...")
    url = f"{BASE_URL}/letters/"
    headers = {"Authorization": f"Token {token}"}
    
    response = requests.get(url, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        letters = response.json()
        print(f"✅ تعداد نامه‌ها: {len(letters)}")
        return letters
    else:
        print(f"❌ خطا: {response.text}")
        return []

def test_update_letter(token, letter_id):
    """تست ویرایش نامه"""
    print(f"\n📌 تست ویرایش نامه {letter_id}...")
    url = f"{BASE_URL}/letters/{letter_id}/"
    headers = {
        "Authorization": f"Token {token}",
        "Content-Type": "application/json"
    }
    data = {
        "subject": "نامه ویرایش شده",
        "body": "محتوای این نامه ویرایش شده است.",
        "receiver": 2
    }
    
    response = requests.put(url, json=data, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        print(f"✅ نامه با موفقیت ویرایش شد")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    else:
        print(f"❌ خطا: {response.text}")

def test_send_letter(token, letter_id):
    """تست ارسال نامه"""
    print(f"\n📌 تست ارسال نامه {letter_id}...")
    url = f"{BASE_URL}/letters/{letter_id}/send/"
    headers = {"Authorization": f"Token {token}"}
    
    response = requests.post(url, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 200:
        print(f"✅ نامه با موفقیت ارسال شد")
        print(json.dumps(response.json(), indent=2, ensure_ascii=False))
    else:
        print(f"❌ خطا: {response.text}")

def test_delete_letter(token, letter_id):
    """تست حذف نامه"""
    print(f"\n📌 تست حذف نامه {letter_id}...")
    url = f"{BASE_URL}/letters/{letter_id}/"
    headers = {"Authorization": f"Token {token}"}
    
    response = requests.delete(url, headers=headers)
    print(f"Status: {response.status_code}")
    
    if response.status_code == 204:
        print(f"✅ نامه با موفقیت حذف شد")
    else:
        print(f"❌ خطا: {response.text}")

def main():
    print("="*50)
    print("🚀 شروع تست APIهای Letter Management System")
    print("="*50)
    
    # 1. لاگین و دریافت توکن
    token = test_login()
    if not token:
        print("\n❌ لاگین ناموفق بود. تست متوقف شد.")
        return
    
    # 2. لیست نامه‌های قبلی
    test_list_letters(token)
    
    # 3. ساخت نامه جدید
    letter_id = test_create_letter(token)
    if not letter_id:
        print("\n❌ ساخت نامه ناموفق بود. تست متوقف شد.")
        return
    
    # 4. ویرایش نامه
    test_update_letter(token, letter_id)
    
    # 5. ارسال نامه
    test_send_letter(token, letter_id)
    
    # 6. لیست نامه‌ها بعد از ارسال
    test_list_letters(token)
    
    # 7. حذف نامه (اختیاری - کامنت کردم چون نامه ارسال شده رو نمیشه حذف)
    # test_delete_letter(token, letter_id)
    
    print("\n" + "="*50)
    print("✅ تست‌ها به پایان رسید!")
    print("="*50)

if __name__ == "__main__":
    main()
