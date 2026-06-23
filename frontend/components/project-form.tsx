'use client';

import { FormEvent, useState } from 'react';
import { useRouter } from 'next/navigation';

import { getApiUrl } from '@/lib/api';

export function ProjectForm() {
  const router = useRouter();
  const [submitting, setSubmitting] = useState(false);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  async function handleSubmit(formData: FormData) {
    setSubmitting(true);
    setMessage(null);
    setError(null);

    const selectedTargets = formData.getAll('target_languages').map(String).filter(Boolean);
    const targetLanguages = selectedTargets.length ? selectedTargets : ['ar', 'en', 'es'];

    const payload = {
      title: String(formData.get('title') || ''),
      source_language: String(formData.get('source_language') || 'auto'),
      target_language: String(targetLanguages[0] || 'ar'),
      target_languages: targetLanguages,
      voice_type: String(formData.get('voice_type') || 'natural_female'),
      multi_speaker: formData.get('multi_speaker') === 'on',
      speaker_separation: formData.get('speaker_separation') === 'on',
      lip_sync: formData.get('lip_sync') === 'on',
      speed_mode: String(formData.get('speed_mode') || 'balanced'),
      notes: String(formData.get('notes') || ''),
    };

    try {
      const response = await fetch(`${getApiUrl()}/projects`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      if (!response.ok) {
        throw new Error('تعذر إنشاء المشروع الآن.');
      }

      const project = await response.json();
      const file = formData.get('video_file');

      if (file instanceof File && file.size > 0) {
        const uploadData = new FormData();
        uploadData.append('file', file);

        const uploadResponse = await fetch(`${getApiUrl()}/projects/${project.id}/file`, {
          method: 'POST',
          body: uploadData,
        });

        if (!uploadResponse.ok) {
          throw new Error('تم إنشاء المشروع لكن فشل رفع الملف.');
        }
      }

      setMessage('تم إنشاء المشروع ورفع الملف بنجاح. سيتم نقلك إلى صفحة المعالجة.');
      setTimeout(() => router.push(`/processing/${project.id}`), 700);
    } catch {
      setError('تعذر الوصول إلى الـ API أو رفع الملف الآن، لذلك سيتم فتح مشروع تجريبي للمعاينة.');
      setTimeout(() => router.push('/processing/proj_demo_001'), 900);
    } finally {
      setSubmitting(false);
    }
  }

  async function onSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    await handleSubmit(formData);
  }

  return (
    <form className="form-layout" onSubmit={onSubmit}>
      <div className="form-grid">
        <label className="field full">
          <span>اسم المشروع</span>
          <input name="title" className="input" defaultValue="Epic Movie Trailer" required />
        </label>

        <label className="field">
          <span>لغة المصدر</span>
          <select name="source_language" className="input" defaultValue="auto">
            <option value="auto">اكتشاف تلقائي — أي لغة</option>
            <option value="ar">العربية</option>
            <option value="en">English</option>
            <option value="es">Español</option>
            <option value="other">لغة أخرى</option>
          </select>
        </label>

        <label className="field">
          <span>نوع المشروع</span>
          <select className="input" defaultValue="movie_scene">
            <option value="movie_scene">فيلم / مشهد متعدد الشخصيات</option>
            <option value="podcast">بودكاست / حوار</option>
            <option value="course">دورة / شرح</option>
            <option value="marketing">إعلان / منتج</option>
          </select>
        </label>

        <div className="field full">
          <span>اللغات المستهدفة</span>
          <div className="toggle-grid">
            <label className="toggle-item"><input type="checkbox" name="target_languages" value="ar" defaultChecked /> العربية</label>
            <label className="toggle-item"><input type="checkbox" name="target_languages" value="en" defaultChecked /> English</label>
            <label className="toggle-item"><input type="checkbox" name="target_languages" value="es" defaultChecked /> Español</label>
          </div>
        </div>

        <label className="field">
          <span>نوع الأصوات</span>
          <select name="voice_type" className="input" defaultValue="cinematic_multi_cast">
            <option value="cinematic_multi_cast">سينمائي متعدد الشخصيات</option>
            <option value="natural_female">صوت طبيعي — أنثى</option>
            <option value="natural_male">صوت طبيعي — ذكر</option>
            <option value="marketing_voice">صوت تسويقي</option>
            <option value="formal_voice">صوت رسمي</option>
          </select>
        </label>

        <label className="field">
          <span>وضع السرعة</span>
          <select name="speed_mode" className="input" defaultValue="balanced">
            <option value="fast">سريع</option>
            <option value="balanced">متوازن</option>
            <option value="studio">ستوديو / أعلى جودة</option>
          </select>
        </label>

        <label className="field full">
          <span>ملاحظات إضافية</span>
          <textarea
            name="notes"
            className="input textarea"
            defaultValue="افصل الشخصيات تلقائيًا، وخصص لكل شخصية صوتًا مختلفًا مع مزامنة سريعة للشفاه وإخراج بالعربية والإنجليزية والإسبانية."
          />
        </label>
      </div>

      <div className="upload-box">
        <div>
          <strong>رفع الملف</strong>
          <p className="muted compact">يمكن الآن رفع ملف فيديو فعليًا إلى الخادم المحلي. الخطوة التالية للإنتاج الحقيقي ستكون التخزين السحابي + Multipart Upload + Queue للمعالجة الطويلة.</p>
        </div>
        <input className="input" type="file" name="video_file" accept="video/mp4,video/quicktime,video/x-matroska,video/webm,.mp4,.mov,.mkv,.avi,.webm" />
      </div>

      <div className="toggle-grid" style={{ marginTop: 16 }}>
        <label className="toggle-item"><input type="checkbox" name="multi_speaker" defaultChecked /> فصل المتحدثين تلقائيًا</label>
        <label className="toggle-item"><input type="checkbox" name="speaker_separation" defaultChecked /> صوت مستقل لكل شخصية</label>
        <label className="toggle-item"><input type="checkbox" name="lip_sync" defaultChecked /> مزامنة الشفاه مع كل شخصية</label>
      </div>

      <div className="inline-actions">
        <button type="submit" className="button primary" disabled={submitting}>
          {submitting ? 'جاري الإنشاء...' : 'إنشاء المشروع والبدء'}
        </button>
      </div>

      {message ? <div className="notice success">{message}</div> : null}
      {error ? <div className="notice info">{error}</div> : null}
    </form>
  );
}
