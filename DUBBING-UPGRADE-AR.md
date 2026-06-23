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

## ما الذي ينقص لجعل الدبلجة فعلية بالكامل؟
1. ASR متعدد اللغات
   - WhisperX
2. Diarization
   - pyannote أو بديل مناسب
3. Translation
   - نموذج ترجمة أو API قوي
4. TTS متعدد الأصوات
   - ElevenLabs / Azure / Coqui / Fish Audio / Cartesia أو غيرها
5. Voice assignment لكل شخصية
6. Lip Sync
   - Wav2Lip / SadTalker / Video Retalking أو بديل إنتاجي
7. Queue + GPU workers
   - Redis + Celery / Dramatiq
8. تخزين سحابي
   - S3 أو Cloudflare R2

## ملاحظة صريحة
النسخة الحالية أصبحت تعكس هذه القدرات في المنتج والـ API، لكن التنفيذ السينمائي الحقيقي لهذه الوعود يحتاج دمج طبقة الذكاء الاصطناعي المذكورة أعلاه.
