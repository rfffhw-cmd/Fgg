import Link from 'next/link';

import { SectionCard, StatusBadge } from '@/components/ui';
import { getApiUrl, getProject } from '@/lib/api';

const langMap: Record<string, string> = {
  ar: 'العربية',
  en: 'English',
  es: 'Español',
  auto: 'اكتشاف تلقائي',
};

function formatLanguage(code: string) {
  return langMap[code] ?? code.toUpperCase();
}

export default async function ResultPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const project = await getProject(id);
  const uploadedVideoUrl = project.file_url ? `${getApiUrl()}${project.file_url}` : null;
  const assets = project.output_assets.map((asset) => ({
    ...asset,
    fullUrl: `${getApiUrl()}${asset.url}`,
  }));
  const dubbedVideoAsset = assets.find((asset) => asset.kind === 'mp4');
  const previewUrl = dubbedVideoAsset?.fullUrl ?? uploadedVideoUrl;
  const showingOriginalVideo = !dubbedVideoAsset && Boolean(uploadedVideoUrl);

  return (
    <section className="page-section">
      <div className="container">
        <div className="row-between" style={{ marginBottom: 20, alignItems: 'flex-end' }}>
          <div>
            <div className="badge">النتيجة النهائية</div>
            <h1 className="page-title">{project.title}</h1>
            <p className="lead">
              {formatLanguage(project.source_language)} ← {project.target_languages.map(formatLanguage).join(' / ')}
            </p>
          </div>
          <StatusBadge status={project.status === 'completed' ? 'completed' : 'review'} />
        </div>

        <div className="result-grid">
          <SectionCard title="المعاينة" subtitle="يتم عرض النسخة المدبلجة إذا كانت جاهزة، وإلا فستظهر النسخة الأصلية مع تنبيه واضح">
            {previewUrl ? (
              <div>
                <video controls style={{ width: '100%', borderRadius: 18, background: '#000' }}>
                  <source src={previewUrl} />
                  متصفحك لا يدعم تشغيل الفيديو.
                </video>
                <div className="inline-actions" style={{ marginTop: 14 }}>
                  {dubbedVideoAsset ? (
                    <a className="button secondary" href={previewUrl} target="_blank" rel="noreferrer">
                      فتح النسخة المدبلجة
                    </a>
                  ) : (
                    <a className="button secondary" href={previewUrl} target="_blank" rel="noreferrer">
                      فتح النسخة الأصلية المرفوعة
                    </a>
                  )}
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

            {showingOriginalVideo ? (
              <div className="upload-box" style={{ marginTop: 16, borderColor: 'rgba(245, 158, 11, 0.4)' }}>
                <strong>تنبيه مهم</strong>
                <p className="muted compact">
                  الفيديو المعروض الآن هو <strong>النسخة الأصلية</strong> وليس نسخة مدبلجة نهائية، لأن المحرك لم ينتج ملف MP4 مدبلج بعد. هذا يحدث عادة عند العمل في وضع تجريبي أو عند غياب مزود دبلجة فعلي / خادم GPU.
                </p>
              </div>
            ) : null}

            <div className="upload-box" style={{ marginTop: 16 }}>
              <strong>ملخص النتيجة</strong>
              <p className="muted compact">
                وضع المحرك الحالي: {project.render_mode}. إذا وجدت ملف MP4 ضمن الملفات المتاحة فهذه هي النسخة المدبلجة، أما إذا لم يظهر ملف MP4 فالمتاح حاليًا مجرد تحليل وملفات وسيطة.
              </p>
            </div>

            {project.transcript_preview ? (
              <div className="upload-box" style={{ marginTop: 16 }}>
                <strong>معاينة النص</strong>
                <p className="muted compact" style={{ whiteSpace: 'pre-wrap' }}>
                  {project.transcript_preview}
                </p>
              </div>
            ) : null}
          </SectionCard>

          <div className="side-stack">
            <SectionCard title="الملفات المتاحة" subtitle="الملفات التي أنشأها المحرك حتى الآن">
              <div className="export-list">
                {assets.length ? (
                  assets.map((asset) => (
                    <div key={asset.url} className="export-item row-between">
                      <div>
                        <strong>{asset.label}</strong>
                        <p className="muted compact">{asset.kind.toUpperCase()}</p>
                      </div>
                      <a className="button secondary" href={asset.fullUrl} target="_blank" rel="noreferrer">
                        فتح
                      </a>
                    </div>
                  ))
                ) : (
                  <div className="note-item">سيظهر هنا Transcript وManifest وملفات الترجمة بعد اكتمال التشغيل.</div>
                )}
              </div>
            </SectionCard>

            <SectionCard title="الأصوات والشخصيات" subtitle="ملخص الشخصيات المكتشفة">
              <div className="notes-list">
                <div className="note-item">عدد الشخصيات: {project.detected_speakers}</div>
                <div className="note-item">Lip Sync: {project.lip_sync ? 'مفعل' : 'غير مفعل'}</div>
                <div className="note-item">Speed Mode: {project.speed_mode}</div>
                {project.speaker_profiles.map((profile) => (
                  <div key={profile} className="note-item">
                    {profile}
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
