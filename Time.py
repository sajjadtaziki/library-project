from persiantools.jdatetime import JalaliDate
import datetime


def subscription_time():
    today = JalaliDate.today()

    while True:
        print("\n--- Subscription Plans ---")
        print("1. 30-day subscription --- 150,000 T")
        print("2. 90-day subscription --- 350,000 T")
        print("3. 180-day subscription --- 600,000 T")
        print("4. 365-day subscription --- 1,100,000 T")

        try:
            num = int(input("Please enter the subscription plan number: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        # تعیین تعداد روز بر اساس انتخاب
        if num == 1:
            days = 30
            price = 150000
        elif num == 2:
            days = 90
            price = 350000
        elif num == 3:
            days = 180
            price = 600000
        elif num == 4:
            days = 365
            price = 1100000
        else:
            print("Invalid choice. Please choose 1-4.")
            continue

        # تأیید پرداخت
        print(f"The {days}-day subscription costs {price:,} Toman.")
        while True:
            confirm = input("Do you wish to proceed with the payment? (Yes/No): ").title()
            if confirm == "Yes":
                future_date = today + datetime.timedelta(days=days)
                print(f"✅ Subscription activated until {future_date}")
                return [today,future_date,days]
            elif confirm == "No":
                print("Please select a new subscription plan.")
                break  # بازگشت به منوی اصلی
            else:
                print("Please enter Yes or No.")