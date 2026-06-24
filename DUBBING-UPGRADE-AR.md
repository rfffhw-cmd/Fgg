# ترقية مشروع DubAI إلى دبلجة متعددة اللغات ومتعددة الشخصيات

## المطلوب الذي تمت إضافته في الواجهة والنموذج البياني
- دعم رفع أي فيديو مع اكتشاف لغة المصدر تلقائيًا
- الإخراج إلى:
  - العربية
  - الإنجليزية
  - الإسبانية
- دعم المشاهد متعددة الشخصيات
- تخصيص صوت مختلف لكل شخصية
- خيار مزامنة الشفاه
- أوضاع سرعة:
  - سريع
  - متوازن
  - ستوديو

## ما تم تنفيذه الآن في الكود
### Frontend
- تحديث الصفحة الرئيسية لتوضيح الدعم متعدد اللغات والشخصيات
- تحديث صفحة إنشاء المشروع لتشمل:
  - target languages متعددة
  - multi speaker
  - speaker separation
  - lip sync
  - speed mode
- تحديث صفحات المعالجة والنتيجة واللوحة لعرض هذه البيانات
- إضافة عرض لسجل المحرك والملفات الناتجة الأولية

### Backend
- توسيع Project schema/model
- إضافة حقول:
  - target_languages
  - multi_speaker
  - speaker_separation
  - lip_sync
  - speed_mode
  - detected_speakers
  - speaker_profiles
  - processing_logs
  - output_assets
  - transcript_preview
  - render_mode
- إضافة migration بسيطة على قاعدة البيانات الحالية
- إضافة محرك معالجة مرحلة أولى يقوم بـ:
  - تشغيل Job بالخلفية بعد رفع الفيديو
  - تحليل مدة الفيديو
  - إنشاء logs للتقدم
  - استخراج صوت المصدر عبر FFmpeg عند توفره
  - إنشاء Transcript Preview
  - إنشاء Manifest وملفات SRT أولية

## ما الذي تمت إضافته في المرحلة الثانية الآن؟
- محرك معالجة بالخلفية بعد رفع الفيديو
- استخراج الصوت من الفيديو عبر FFmpeg عند توفره
- دعم وضع `openai-assisted` إذا تم ضبط `OPENAI_API_KEY`
- Transcription عبر OpenAI Whisper API
- Translation عبر OpenAI Chat API
- TTS عبر OpenAI Speech API
- إنشاء ملفات حقيقية إضافية عند توفر المفاتيح:
  - Source Transcript
  - Source Segments JSON
  - SRT Source
  - SRT لكل لغة هدف
  - Dubbed WAV لكل لغة
  - Dubbed MP4 لكل لغة
- fallback تلقائي إلى وضع Hybrid Demo إذا لم يتم ضبط مفاتيح الذكاء الاصطناعي

## ما الذي تمت إضافته الآن لمسار Self-Hosted؟
- مزود محلي جديد: `backend/app/selfhosted_provider.py`
- دعم اختيار المزود عبر `DUBBING_PROVIDER`
- وضع `self-hosted` داخل المحرك
- ملف حزم منفصل: `backend/requirements-selfhosted.txt`
- ملف تشغيل: `docker-compose.selfhosted.yml`
- ملف شرح: `SELF-HOSTED-SETUP-AR.md`

## ما الذي ينقص للوصول إلى مستوى سينمائي أقوى؟
1. Diarization حقيقي بدل الإسناد heuristics
   - pyannote أو بديل مناسب
2. Voice assignment أكثر احترافية لكل شخصية
3. Lip Sync فعلي على مستوى الوجوه
   - Wav2Lip / SadTalker / Video Retalking أو بديل إنتاجي
4. Queue + GPU workers للإنتاج الكبير
   - Redis + Celery / Dramatiq
5. تخزين سحابي دائم
   - S3 أو Cloudflare R2
6. مراجعة بشرية وتحرير النص قبل التصدير النهائي

## ملاحظة صريحة
النسخة الحالية أصبحت تحتوي على مسارين:
- `openai-assisted`
- `self-hosted`

لكن مسار self-hosted يحتاج تثبيت النماذج محليًا وخادمًا أقوى من Render المجاني، ويفضل GPU واضح إذا كنت تريد أداءً حقيقيًا للفيديوهات الطويلة.
