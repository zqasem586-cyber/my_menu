from flask import Flask, render_template

app = Flask(__name__)

# قاعدة بيانات تجريبية (يمكنك لاحقاً ربطها بـ SQLite)
menu_data = [
    {"id": 1, "name": "حلا دوار الشمس", "price": "15 JD", "desc": "طبقات من البسكويت والكراميل بتصميم يحاكي زهرة الشمس."},
    {"id": 2, "name": "السينابون", "price": "12 JD", "desc": "لفائف القرفة الهشة مع صوص الجبن الغني والمكسرات."},
    {"id": 3, "name": "حلا التركية واللوتس", "price": "18 JD", "desc": "مزيج ساحر بين نكهة القهوة التركية وزبدة اللوتس."},
    {"id": 4, "name": "ترفل الشوكولاتة والفراولة", "price": "20 JD", "desc": "كرات الشوكولاتة الفاخرة المحشوة بقطع الفراولة الطازجة."},
    {"id": 5, "name": "ليالي لبنان", "price": "10 JD", "desc": "طبق القشطة والفستق الحلبي التقليدي بلمسة عصرية."}
]

contact_info = {
    "phone": "0781654126",
    "location": "الزرقاء، الأردن",
    "whatsapp": "0781654126"
}

@app.route('/')
def home():
    return render_template('index.html', menu=menu_data, contact=contact_info)

if __name__ == '__main__':
    # تشغيل السيرفر على الهوست المحلي
    app.run(debug=True, port=5000)