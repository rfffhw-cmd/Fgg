# نشر مشروع DubAI والحصول على رابط عام

## مهم جدًا
لا يمكن إنشاء رابط إنترنت عام تلقائيًا من داخل هذه البيئة بدون حساب استضافة مرتبط بك.
لكن المشروع الآن **جاهز جدًا للنشر**، وهذه أسرع طريقة عملية:

---

## الخيار الموصى به
- **Frontend:** Vercel
- **Backend:** Render
- **Database:** Neon أو Supabase Postgres أو Render Postgres
- **Storage مؤقت حاليًا:** ملفات محلية داخل الخادم

> في الإنتاج الحقيقي يفضّل لاحقًا نقل تخزين الفيديو إلى S3 أو Cloudflare R2.

---

## 1) نشر الـ Backend على Render

### مجلد النشر
- `dubai-platform/backend`

### الإعدادات
- Runtime: Python
- Build Command:
```bash
pip install -r requirements.txt
```
- Start Command:
```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

### Environment Variables
أضف هذه القيم:
```bash
BACKEND_CORS_ORIGINS=https://YOUR-FRONTEND.vercel.app
DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:5432/DBNAME
STORAGE_DIR=/opt/render/project/src/uploads
```

### بعد النشر
سيعطيك Render رابطًا مثل:
```text
https://dubai-api.onrender.com
```

اختبره عبر:
```text
https://dubai-api.onrender.com/health
```

---

## 2) نشر الـ Frontend على Vercel

### مجلد النشر
- `dubai-platform/frontend`

### Framework
- Next.js

### Environment Variables
```bash
NEXT_PUBLIC_API_URL=https://dubai-api.onrender.com
API_URL=https://dubai-api.onrender.com
```

### بعد النشر
سيعطيك Vercel رابطًا مثل:
```text
https://dubai-dubbing.vercel.app
```

---

## 3) بعد النشر
بعد أن تحصل على الرابطين:
- frontend link
- backend link

تأكد أن:
- `BACKEND_CORS_ORIGINS` في Render يحتوي رابط Vercel
- `NEXT_PUBLIC_API_URL` في Vercel يحتوي رابط Render

ثم أعد Deploy إذا لزم.

---

## 4) المسارات الجاهزة بعد النشر
مثال:
- الصفحة الرئيسية:
```text
https://dubai-dubbing.vercel.app
```
- لوحة التحكم:
```text
https://dubai-dubbing.vercel.app/dashboard
```
- رفع مشروع:
```text
https://dubai-dubbing.vercel.app/upload
```
- API Health:
```text
https://dubai-api.onrender.com/health
```

---

## 5) ملاحظات حالية
### الموجود الآن
- إنشاء مشروع فعلي
- حفظ المشروع في قاعدة بيانات
- رفع ملف فيديو فعلي إلى الخادم
- عرض المشروع في اللوحة
- صفحة نتيجة بها معاينة للفيديو المرفوع

### غير مكتمل إنتاجيًا بعد
- تخزين سحابي حقيقي للفيديوهات
- Queue للمعالجة الطويلة
- Whisper / TTS / FFmpeg
- نظام مستخدمين ومدفوعات

---

## 6) إذا أردت رابطًا واحدًا فقط
يمكن لاحقًا جعل المشروع خلف دومين واحد مثل:
```text
https://app.yourdomain.com
```
لكن هذا يحتاج:
- دومين
- إعداد DNS
- وربما Reverse Proxy

---

## 7) أسرع نتيجة
أسرع طريقة للحصول على رابط اليوم:
1. انشر backend على Render
2. انشر frontend على Vercel
3. انسخ الروابط الناتجة

وسيصبح لديك موقع دبلجة مباشر على الإنترنت.
