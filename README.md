# DubAI Real App Starter

تم إنشاء بداية **موقع حقيقي** لمنصة دبلجة الفيديو بالذكاء الاصطناعي.

## ما الذي أصبح حقيقيًا الآن؟
- Frontend مبني على **Next.js + TypeScript**
- Backend مبني على **FastAPI**
- قاعدة بيانات حقيقية عبر **SQLAlchemy**
- دعم **رفع ملف فيديو فعلي** إلى الخادم
- تشغيل محلي عبر **Docker Compose** مع **PostgreSQL**
- دعم محلي بسيط بدون Docker عبر **SQLite**

## التقنية المستخدمة
- Frontend: Next.js (App Router)
- Backend: FastAPI
- ORM: SQLAlchemy
- Database:
  - SQLite افتراضيًا للتجربة السريعة
  - PostgreSQL عبر Docker للنمط الأقرب للإنتاج
- Local file storage: uploads folder

## المجلدات
- `frontend/` — واجهة الموقع
- `backend/` — API الخلفية
- `.env.example` — متغيرات البيئة الأساسية
- `docker-compose.yml` — تشغيل الواجهة والخلفية وقاعدة البيانات

## الصفحات الجاهزة
- `/` الصفحة الرئيسية
- `/auth` تسجيل الدخول
- `/dashboard` لوحة التحكم
- `/upload` إنشاء مشروع جديد ورفع فيديو
- `/processing/[id]` متابعة الحالة
- `/result/[id]` صفحة النتيجة
- `/admin` لوحة الإدارة

## API الجاهزة
- `GET /health`
- `GET /languages`
- `GET /projects`
- `POST /projects`
- `GET /projects/{project_id}`
- `POST /projects/{project_id}/file`
- `GET /admin/metrics`

## التشغيل المحلي بدون Docker
### 1) الخلفية
```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

سيتم إنشاء قاعدة SQLite محليًا تلقائيًا.

### 2) الواجهة
```bash
cd frontend
npm install
npm run dev
```

## التشغيل عبر Docker
```bash
docker compose up --build
```

الخدمات:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000
- PostgreSQL: localhost:5432

## متغيرات البيئة
انسخ `.env.example` ثم استخدم القيم المناسبة.

### للواجهة
- `NEXT_PUBLIC_API_URL=http://localhost:8000`
- `API_URL=http://localhost:8000`

### للخلفية
- `BACKEND_CORS_ORIGINS=http://localhost:3000,http://127.0.0.1:3000`
- `DATABASE_URL=sqlite:///./dubai.db`
- `STORAGE_DIR=./uploads`

## ماذا يحدث الآن عند إنشاء مشروع؟
1. الواجهة ترسل طلب إنشاء مشروع إلى FastAPI
2. يتم حفظ المشروع في قاعدة البيانات
3. إذا اختار المستخدم ملف فيديو، يتم رفعه إلى الخادم وربطه بالمشروع
4. تظهر بيانات المشروع في لوحة التحكم وصفحة المعالجة

## التشغيل Self-Hosted
### تثبيت الحزم الإضافية
```bash
cd backend
pip install -r requirements.txt
pip install -r requirements-selfhosted.txt
```

### تشغيل الوضع المحلي الكامل
```bash
export DUBBING_PROVIDER=self_hosted
export SELF_HOSTED_ENABLED=true
export SELF_HOSTED_DEVICE=cuda
uvicorn app.main:app --reload --port 8000
```

أو استخدم:
```bash
docker compose -f docker-compose.selfhosted.yml up --build
```

## ما الذي ينقص ليصبح منتجًا إنتاجيًا كاملًا؟
1. رفع مباشر إلى S3 أو Cloudflare R2
2. Multipart upload للملفات الضخمة
3. Queue للمعالجة: Redis + Celery / Dramatiq
4. Diarization حقيقي لكل شخصية
5. Lip Sync فعلي للفيديو
6. PostgreSQL مُدار سحابيًا للإنتاج
7. نظام مستخدمين ومصادقة حقيقية
8. اشتراكات ومدفوعات
9. WebSocket أو SSE لتحديث التقدم لحظيًا

## نشر مقترح
- Frontend على Vercel
- Backend على Render / Fly.io / Railway
- Database على Neon / Supabase / RDS
- Storage على S3 أو Cloudflare R2

## ملف النشر بالعربي
راجع:
- `DEPLOY-AR.md`

## ملاحظة
الواجهة ما زالت تحتوي على بيانات احتياطية للعرض إذا كان الـ API غير متاح، لكن عند تشغيل الخلفية ستقرأ البيانات الحقيقية منه مباشرة.
