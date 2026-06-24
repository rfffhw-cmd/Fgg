# نشر نسخة Self-Hosted على Runpod GPU

## الهدف
تشغيل محرك الدبلجة المحلي الحقيقي خارج Render على خادم GPU، مع إبقاء الواجهة الحالية كما هي.

## النتيجة النهائية المتوقعة
- **Frontend** يبقى على:
  - `https://vvgh.onrender.com`
- **Backend self-hosted** ينتقل إلى سيرفر GPU
- بعد ذلك يتم تغيير متغير `NEXT_PUBLIC_API_URL` في الواجهة إلى رابط الـ backend الجديد

---

## الملفات الجاهزة لهذا المسار
- `backend/Dockerfile.selfhosted`
- `backend/requirements-selfhosted.txt`
- `backend/start-selfhosted.sh`
- `docker-compose.selfhosted.yml`
- `SELF-HOSTED-SETUP-AR.md`

---

## لماذا Runpod؟
لأنه مناسب لـ:
- GPU on-demand
- تشغيل Docker containers
- أسعار مناسبة مقارنة ببعض البدائل
- جيد لتجارب النماذج المحلية

---

## المواصفات المقترحة كبداية
### للتجربة الأولى
- GPU: RTX 3090 أو A5000 أو ما يعادلها
- RAM: 24GB أو أكثر
- Disk: 50GB+

### للإنتاج المتوسط
- GPU: A10 / A40 / L4 / A100 حسب الميزانية

---

## الخطوات
### 1) افتح Runpod
- أنشئ Pod جديد
- اختر GPU مناسب
- اختر Template يدعم Docker أو Ubuntu + Docker

### 2) ارفع المشروع
إما:
- عبر GitHub clone
أو
- عبر رفع المشروع مضغوطًا

### 3) على السيرفر
```bash
git clone https://github.com/rfffhw-cmd/Fgg.git
cd Fgg/dubai-platform/backend
```

### 4) ابنِ صورة self-hosted
```bash
docker build -f Dockerfile.selfhosted -t dubai-selfhosted-backend .
```

### 5) شغّل الحاوية
```bash
docker run --gpus all -p 8000:8000 \
  -e BACKEND_CORS_ORIGINS="https://vvgh.onrender.com" \
  -e DATABASE_URL="sqlite:///./dubai.db" \
  -e STORAGE_DIR="/app/uploads" \
  -e DUBBING_PROVIDER="self_hosted" \
  -e SELF_HOSTED_ENABLED="true" \
  -e SELF_HOSTED_DEVICE="cuda" \
  -e SELF_HOSTED_MODELS_DIR="/app/models" \
  -e SELF_HOSTED_WHISPER_MODEL="large-v3" \
  -e SELF_HOSTED_TRANSLATION_MODEL="facebook/nllb-200-distilled-600M" \
  -e SELF_HOSTED_TTS_MODEL="tts_models/multilingual/multi-dataset/xtts_v2" \
  -v $(pwd)/uploads:/app/uploads \
  -v $(pwd)/models:/app/models \
  dubai-selfhosted-backend
```

### 6) اختبر الـ API
```bash
curl http://YOUR_GPU_SERVER_IP:8000/health
curl http://YOUR_GPU_SERVER_IP:8000/provider-status
```

---

## 7) ربط الواجهة الحالية بالـ backend الجديد
بعد نجاح تشغيل backend المحلي، حدّث متغيرات الواجهة على Render:
- `NEXT_PUBLIC_API_URL=https://YOUR_GPU_SERVER_URL`
- `API_URL=https://YOUR_GPU_SERVER_URL`

ثم أعد deploy للواجهة.

---

## 8) ملاحظات مهمة
### self-hosted لن يعمل جيدًا على Render المجاني
لأنك تحتاج:
- GPU
- تحميل نماذج كبيرة
- زمن معالجة أكبر

### أول تشغيل قد يكون بطيئًا
لأن النماذج ستُنزل أول مرة إلى مجلد `models`.

---

## 9) ما الذي تتوقعه بعد التفعيل؟
- تفريغ الصوت محليًا عبر `faster-whisper`
- ترجمة محلية عبر `NLLB`
- أصوات محلية عبر `XTTS`
- ملفات WAV/MP4 مدبلجة فعلية بدل الملفات الوهمية فقط

---

## 10) ما الذي ما زال يحتاج تطوير لاحق؟
- Diarization حقيقي لكل متحدث
- Voice cloning من عينات منفصلة
- Lip Sync فعلي
- Queue منفصل للمعالجة
- تخزين سحابي ثابت

---

## الخلاصة
أصبح المشروع مجهزًا لمسار Self-Hosted، والخطوة التنفيذية القادمة هي نشر backend على سيرفر GPU مثل Runpod ثم ربط الواجهة الحالية به.
