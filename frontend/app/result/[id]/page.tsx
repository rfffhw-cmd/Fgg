import Link from 'next/link';

import { SectionCard, StatusBadge } from '@/components/ui';
import { getApiUrl, getProject } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'العربية',
  en: 'English',
  es: 'Español',
  auto: 'تلقائي',
};

export default async function ResultPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const project = await getProject(id);
  const uploadedVideoUrl = project.file_url ? `${getApiUrl()}${project.file_url}` : null;

  return (
    <section className="page-section">
      <div className="container">
        <div className="row-between" style={{ marginBottom: 20, alignItems: 'flex-end' }}>
          <div>
            <div className="badge">النتيجة النهائية</div>
            <h1 className="page-title">{project.title}</h1>
            <p className="lead">
              {langMap[project.source_language]} ← {langMap[project.target_language]}
            </p>
          </div>
          <StatusBadge status={project.status === 'completed' ? 'completed' : 'review'} />
        </div>

        <div className="result-grid">
          <SectionCard title="المعاينة" subtitle="إذا تم رفع ملف فسيظهر رابط مباشر من الخادم">
            {uploadedVideoUrl ? (
              <div>
                <video controls style={{ width: '100%', borderRadius: 18, background: '#000' }}>
                  <source src={uploadedVideoUrl} />
                  متصفحك لا يدعم تشغيل الفيديو.
                </video>
                <div className="inline-actions" style={{ marginTop: 14 }}>
                  <a className="button secondary" href={uploadedVideoUrl} target="_blank" rel="noreferrer">
                    فتح الفيديو المرفوع
                  </a>
                </div>
              </div>
            ) : (
              <div className="video-placeholder">
                <div>
                  <div style={{ fontSize: 54 }}>▶</div>
                  <strong style={{ display: 'block', fontSize: 24, marginTop: 10 }}>{project.title}</strong>
                  <p className="muted compact">ارفع ملف فيديو من صفحة إنشاء المشروع، وبعدها سيظهر رابط المعاينة هنا.</p>
                </div>
              </div>
            )}

            <div className="upload-box" style={{ marginTop: 16 }}>
              <strong>آخر ملاحظة</strong>
              <p className="muted compact">يمكن في المرحلة القادمة إضافة محرر نصوص للترجمة قبل إعادة التصدير وربط المخرجات النهائية المدبلجة.</p>
            </div>
          </SectionCard>

          <div className="side-stack">
            <SectionCard title="الملفات المتاحة" subtitle="شكل التنزيلات النهائية">
              <div className="export-list">
                {project.outputs.map((output) => (
                  <div key={output} className="export-item row-between">
                    <div>
                      <strong>{output.toUpperCase()}</strong>
                      <p className="muted compact">مخرج جاهز للتنزيل</p>
                    </div>
                    <button className="button secondary" type="button">
                      تنزيل
                    </button>
                  </div>
                ))}
              </div>
            </SectionCard>

            <SectionCard title="إجراءات سريعة" subtitle="تنقل سريع بين الصفحات">
              <div className="notes-list">
                <Link href={`/processing/${project.id}`} className="note-item">
                  العودة إلى حالة المعالجة
                </Link>
                <Link href="/upload" className="note-item">
                  إنشاء مشروع جديد
                </Link>
                <Link href="/dashboard" className="note-item">
                  العودة إلى لوحة التحكم
                </Link>
              </div>
            </SectionCard>
          </div>
        </div>
      </div>
    </section>
  );
}
