# تشغيل DubAI كنظام Self-Hosted بدون الاعتماد على مزودات خارجية

## الهدف
تشغيل منصة الدبلجة على خادمك أنت باستخدام نماذج محلية بدل OpenAI أو مواقع خارجية.

## ما تم تجهيزه في المشروع
- وضع جديد للمحرك: `self_hosted`
- ملف متطلبات إضافي:
  - `backend/requirements-selfhosted.txt`
- ملف تشغيل مخصص:
  - `docker-compose.selfhosted.yml`
- مزود محلي جديد:
  - `backend/app/selfhosted_provider.py`

## المكونات المقترحة محليًا
1. **Transcription**
   - `faster-whisper`
2. **Translation**
   - `transformers` + `facebook/nllb-200-distilled-600M`
3. **TTS**
   - `Coqui XTTS`
4. **Media**
   - `FFmpeg`

## ملاحظة مهمة جدًا
هذا المسار يحتاج **GPU** عمليًا، ويفضل بطاقة NVIDIA مع CUDA.

## متغيرات البيئة الأساسية
```env
DUBBING_PROVIDER=self_hosted
SELF_HOSTED_ENABLED=true
SELF_HOSTED_DEVICE=cuda
SELF_HOSTED_MODELS_DIR=/app/models
SELF_HOSTED_WHISPER_MODEL=large-v3
SELF_HOSTED_TRANSLATION_MODEL=facebook/nllb-200-distilled-600M
SELF_HOSTED_TTS_MODEL=tts_models/multilingual/multi-dataset/xtts_v2
```

## التثبيت المحلي
### الخلفية
```bash
cd backend
pip install -r requirements.txt
pip install -r requirements-selfhosted.txt
uvicorn app.main:app --reload --port 8000
```

### عبر Docker Compose المخصص
```bash
docker compose -f docker-compose.selfhosted.yml up --build
```

## ما الذي يفعله الوضع Self-Hosted؟
- يحاول استخدام Whisper المحلي لتفريغ الصوت
- يحاول ترجمة النصوص إلى العربية والإنجليزية والإسبانية عبر نموذج محلي
- يحاول توليد صوت محلي عبر Coqui XTTS
- يبني ملفات مخرجات محلية بدل الاعتماد على API خارجي

## ما الذي ما زال ينقص للوصول إلى مستوى إنتاجي سينمائي؟
1. **Diarization حقيقي**
   - `pyannote.audio`
2. **Voice cloning لكل شخصية من عينات مستقلة**
3. **Lip Sync فعلي**
   - `Wav2Lip` أو بديل مناسب
4. **GPU Worker منفصل**
5. **تخزين سحابي**

## اقتراح المعمارية الأفضل
- Frontend على نفس الواجهة الحالية
- Backend API لإدارة المشاريع
- Worker GPU منفصل لمعالجة الفيديوهات الثقيلة
- قاعدة بيانات PostgreSQL
- تخزين على S3/R2 أو NAS

## الخلاصة
النسخة الحالية من المشروع أصبحت تحتوي على بداية جدية لمسار Self-Hosted، لكن لتشغيله فعليًا تحتاج خادمًا أقوى من Render المجاني ويفضل GPU.
