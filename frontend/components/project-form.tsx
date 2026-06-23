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

    const payload = {
      title: String(formData.get('title') || ''),
      source_language: String(formData.get('source_language') || 'auto'),
      target_language: String(formData.get('target_language') || 'ar'),
      voice_type: String(formData.get('voice_type') || 'natural_female'),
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
          <input name="title" className="input" defaultValue="Marketing Campaign Video" required />
        </label>

        <label className="field">
          <span>لغة المصدر</span>
          <select name="source_language" className="input" defaultValue="en">
            <option value="auto">تلقائي</option>
            <option value="ar">العربية</option>
            <option value="en">English</option>
            <option value="es">Español</option>
          </select>
        </label>

        <label className="field">
          <span>اللغة المستهدفة</span>
          <select name="target_language" className="input" defaultValue="ar">
            <option value="ar">العربية</option>
            <option value="en">English</option>
            <option value="es">Español</option>
          </select>
        </label>

        <label className="field">
          <span>نوع الصوت</span>
          <select name="voice_type" className="input">
            <option value="natural_female">صوت طبيعي — أنثى</option>
            <option value="natural_male">صوت طبيعي — ذكر</option>
            <option value="marketing_voice">صوت تسويقي</option>
            <option value="formal_voice">صوت رسمي</option>
          </select>
        </label>

        <label className="field">
          <span>أسلوب الإلقاء</span>
          <select className="input" defaultValue="طبيعي">
            <option>طبيعي</option>
            <option>رسمي</option>
            <option>تعليمي</option>
            <option>إعلاني</option>
          </select>
        </label>

        <label className="field full">
          <span>ملاحظات إضافية</span>
          <textarea
            name="notes"
            className="input textarea"
            defaultValue="احتفظ بالموسيقى الخلفية واجعل النبرة مناسبة للمحتوى التسويقي."
          />
        </label>
      </div>

      <div className="upload-box">
        <div>
          <strong>رفع الملف</strong>
          <p className="muted compact">يمكن الآن رفع ملف فيديو فعليًا إلى الخادم المحلي. الخطوة القادمة ستكون نقل هذا الرفع إلى S3 أو Cloudflare R2 ودعم multipart upload.</p>
        </div>
        <input className="input" type="file" name="video_file" accept="video/mp4,video/quicktime,video/x-matroska,video/webm,.mp4,.mov,.mkv,.avi,.webm" />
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
