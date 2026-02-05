import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from letters.models import Letter
from django.utils import timezone

User = get_user_model()

def create_users():
    """ساخت کاربران نمونه"""
    print("🔹 در حال ساخت کاربران...")
    
    users_data = [
        {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123', 'first_name': 'مدیر', 'last_name': 'سیستم', 'is_staff': True, 'is_superuser': True},
        {'username': 'ali', 'email': 'ali@example.com', 'password': 'ali123', 'first_name': 'علی', 'last_name': 'احمدی'},
        {'username': 'sara', 'email': 'sara@example.com', 'password': 'sara123', 'first_name': 'سارا', 'last_name': 'رضایی'},
        {'username': 'reza', 'email': 'reza@example.com', 'password': 'reza123', 'first_name': 'رضا', 'last_name': 'محمدی'},
        {'username': 'maryam', 'email': 'maryam@example.com', 'password': 'maryam123', 'first_name': 'مریم', 'last_name': 'کریمی'},
    ]
    
    created_users = {}
    
    for user_data in users_data:
        username = user_data['username']
        email = user_data['email']
        
        # چک کردن username یا email
        user = User.objects.filter(username=username).first() or User.objects.filter(email=email).first()
        
        if user:
            print(f"  ⚠️  کاربر {username} قبلاً وجود دارد")
            created_users[username] = user
        else:
            try:
                user = User.objects.create_user(
                    username=user_data['username'],
                    email=user_data['email'],
                    password=user_data['password'],
                    first_name=user_data['first_name'],
                    last_name=user_data['last_name'],
                    is_staff=user_data.get('is_staff', False),
                    is_superuser=user_data.get('is_superuser', False),
                )
                created_users[username] = user
                print(f"  ✅ کاربر {username} ساخته شد")
            except Exception as e:
                print(f"  ❌ خطا در ساخت کاربر {username}: {e}")
                continue
    
    return created_users


def create_letters(users):
    """ساخت نامه‌های نمونه"""
    print("\n🔹 در حال ساخت نامه‌ها...")
    
    # حذف نامه‌های قبلی (اختیاری)
    old_count = Letter.objects.count()
    if old_count > 0:
        print(f"  ⚠️  {old_count} نامه قبلی حذف می‌شود...")
        Letter.objects.all().delete()
    
    letters_data = [
        {
            'sender': 'admin',
            'receiver': 'ali',
            'subject': 'گزارش پروژه ماهانه',
            'body': 'لطفاً گزارش پیشرفت پروژه را تا پایان هفته ارسال نمایید.',
            'status': 'sent',
        },
        {
            'sender': 'ali',
            'receiver': 'admin',
            'subject': 'درخواست مرخصی',
            'body': 'احتراماً به استحضار می‌رساند که به دلیل مسائل شخصی نیاز به سه روز مرخصی دارم.',
            'status': 'sent',
        },
        {
            'sender': 'sara',
            'receiver': 'reza',
            'subject': 'جلسه هماهنگی',
            'body': 'جلسه هماهنگی پروژه فردا ساعت 10 صبح برگزار می‌شود.',
            'status': 'sent',
        },
        {
            'sender': 'reza',
            'receiver': 'maryam',
            'subject': 'ارسال اسناد',
            'body': 'لطفاً اسناد مربوط به قرارداد را در اسرع وقت ارسال نمایید.',
            'status': 'sent',
        },
        {
            'sender': 'admin',
            'receiver': 'sara',
            'subject': 'پیش‌نویس: بررسی عملکرد',
            'body': 'این یک پیش‌نویس برای بررسی عملکرد تیم است.',
            'status': 'draft',
        },
        {
            'sender': 'maryam',
            'receiver': 'admin',
            'subject': 'تأیید حضور در جلسه',
            'body': 'با سلام، حضور در جلسه فردا را تأیید می‌نمایم.',
            'status': 'sent',
        },
        {
            'sender': 'reza',
            'receiver': 'ali',
            'subject': 'همکاری در پروژه جدید',
            'body': 'آیا امکان همکاری در پروژه جدید را دارید؟',
            'status': 'sent',
        },
        {
            'sender': 'sara',
            'receiver': 'maryam',
            'subject': 'دعوت به ناهار کاری',
            'body': 'لطفاً فردا ساعت 12 برای ناهار کاری در رستوران حضور یابید.',
            'status': 'sent',
        },
    ]
    
    created_count = 0
    
    for letter_data in letters_data:
        sender = users.get(letter_data['sender'])
        receiver = users.get(letter_data['receiver'])
        
        if not sender or not receiver:
            print(f"  ⚠️  کاربران برای نامه '{letter_data['subject']}' یافت نشد")
            continue
        
        try:
            letter = Letter.objects.create(
                sender=sender,
                receiver=receiver,
                subject=letter_data['subject'],
                body=letter_data['body'],
                status=letter_data['status'],
                sent_at=timezone.now() if letter_data['status'] == 'sent' else None,
            )
            
            created_count += 1
            status_fa = 'ارسال شده ✉️' if letter_data['status'] == 'sent' else 'پیش‌نویس 📝'
            print(f"  ✅ {status_fa} - '{letter_data['subject']}'")
            
        except Exception as e:
            print(f"  ❌ خطا در ساخت نامه '{letter_data['subject']}': {e}")
    
    return created_count


def main():
    print("=" * 60)
    print("🚀 شروع ساخت داده‌های اولیه")
    print("=" * 60)
    
    # ساخت کاربران
    users = create_users()
    
    # ساخت نامه‌ها
    letters_count = create_letters(users)
    
    print("\n" + "=" * 60)
    print(f"✅ تمام! {len(users)} کاربر و {letters_count} نامه ساخته شد")
    print("=" * 60)
    
    print("\n📌 اطلاعات ورود:")
    print("  👤 admin / admin123 (مدیر)")
    print("  👤 ali / ali123")
    print("  👤 sara / sara123")
    print("  👤 reza / reza123")
    print("  👤 maryam / maryam123")
    
    print("\n💡 برای ورود به سایت:")
    print("  🌐 http://127.0.0.1:8000/accounts/login/")


if __name__ == '__main__':
    main()
